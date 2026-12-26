import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
import caminhos
import batalha as B,campo as K,rend,glb,json,glob,hashlib,re,pickle,collections,traceback,shutil
from concurrent.futures import ProcessPoolExecutor
R=caminhos.ORIGINAL;D=None
NM=json.load(open(H+'/names.json'))['E']
def safe(s):return re.sub(r'[^A-Za-z0-9]+','_',s).strip('_')
def prev(g,rel,yaw=25,pitch=8,**k):
    d=rend.Doc(g);an=0 if d.j.get('animations') else None
    p=f'{D}/previas/{rel}.png';os.makedirs(os.path.dirname(p),exist_ok=True);d.draw(an,0,yaw=yaw,pitch=pitch,W=320,H=320,**k).save(p,optimize=True)
def run(dj):
    global D
    D,j=dj;k=j[0]
    try:
        if k=='bat':
            _,f,sub,name=j;g=f'{D}/{sub}/{name}.glb';w=f'{D}/armas' if sub=='personagens_batalha' else None;r=B.convert(f,g,name,w)
            if not r['tri']:return j,r
            prev(g,f'{sub}/{name}')
            if w:
                for x in glob.glob(f'{w}/{glob.escape(name)}_arma_??.glb'):prev(x,'armas/'+os.path.basename(x)[:-4],yaw=65)
            return j,r
        if k=='sta':
            _,f,name=j;g=f'{D}/cenarios_de_batalha/{name}.glb';r=B.stage(f,g,name)
            if r['tri']:prev(g,f'cenarios_de_batalha/{name}',yaw=20,pitch=28,nosky=r['perto']>60)
            return j,r
        if k=='cam':
            _,sub,name,cid,src,anims=j;A=[]
            if src[0]=='bcx':
                b,s,nb,np_,na,_x=K.bcx(R+'FIELD/'+src[1]+'.BCX');vr=K.VR(None,0,cid)
            else:
                b,h,M=K.models_bsx(R+'FIELD/'+src[1]+'.BSX');m=M[src[2]];s=m['sk'];nb=m['nb'];np_=m['raw'][35];na=0;vr=K.VR(b,h,cid)
            bo,ms,tx=K.geo(b,s,nb,np_,vr);seen=set()
            for q in range(na):
                x=K.fanim(b,s+4*nb+32*np_+16*q,bo)
                if x:A.append((f'base_{q}',)+x);seen.add(repr((x[0].tolist(),x[1].tolist())))
            last=None;bad=0
            for fn,i in anims:
                if last!=fn:b,h,M=K.models_bsx(R+'FIELD/'+fn+'.BSX');last=fn
                m=M[i];w=m['raw']
                for q in range(w[47]):
                    x=K.fanim(b,m['sk']+4*m['nb']+32*w[35]+16*q,bo)
                    if not x:bad+=1;continue
                    key=hashlib.md5(repr((x[0].tolist(),x[1].tolist(),{c:v.tolist() for c,v in x[2].items()})).encode()).digest()
                    if key in seen:continue
                    seen.add(key);A.append((f'{fn}_m{i:02d}_a{q}',)+x)
            g=f'{D}/{sub}/{name}.glb';t=glb.build(g,name,bo,ms,tx,A,30)
            if t:prev(g,f'{sub}/{name}')
            return j,dict(tri=t,ossos=nb,anims=len(A),incompat=bad)
    except Exception:return j,dict(erro=traceback.format_exc()[-700:])
def converter(saida,L,processos=4):
    global D
    D=saida;J=[]
    for s in('inimigos','personagens_batalha','armas','cenarios_de_batalha','personagens_campo','personagens_secundarios','objetos_de_campo'):os.makedirs(f'{D}/{s}',exist_ok=True)
    seen={};dup={}
    for f in sorted(glob.glob(R+'ENEMY?/*.LZS')):
        n=os.path.basename(f)[:-4]
        if n=='SEFFECT':continue
        if not n.startswith('ENEMY'):J.append(('bat',f,'personagens_batalha',n));continue
        h=hashlib.md5(open(f,'rb').read()).hexdigest()
        if h in seen:dup[n]=seen[h];continue
        seen[h]=n;i=str(int(n[5:]));nn=[x for x in NM.get(i,[]) if x and '~' not in x];J.append(('bat',f,'inimigos',n+('_'+safe(nn[0]) if nn else '')))
    for f in sorted(glob.glob(R+'STAGE?/STAGE*.LZS')):J.append(('sta',f,os.path.basename(f)[:-4]))
    C=['CLOUD','EARITH','BALLET','TIFA','RED','CID','YUFI','KETCY','VINCENT'];main=collections.defaultdict(list);G={}
    tc={}
    for x in L:
        if x[5]==0:
            if x[2]<9 and x[7]:main[x[2]].append((x[0],x[1]))
            continue
        if not x[6]:continue
        if x[0] not in tc:
            b,h,M=K.models_bsx(R+'FIELD/'+x[0]+'.BSX');tc[x[0]]=hashlib.md5(b[h+K.u32(b,h+8):]).hexdigest()
        tk=tc[x[0]] if any(not u.endswith('1c1478') for u in x[10]) else ''
        G.setdefault((x[9],x[2],tk,x[5]),[]).append((x[0],x[1]))
    for i,n in enumerate(C):J.append(('cam','personagens_campo',n,i,('bcx',n),main[i]))
    for (h,cid,tk,nb),v in G.items():J.append(('cam','personagens_secundarios' if cid<33 else 'objetos_de_campo',f'{v[0][0]}_m{v[0][1]:02d}',cid,('bsx',)+v[0],v))
    print(len(J),'trabalhos; inimigos repetidos',len(dup),flush=True)
    J.sort(key=lambda j:-(len(j[5])*3 if j[0]=='cam' else 30))
    with ProcessPoolExecutor(processos) as e:Q=list(e.map(run,[(D,j) for j in J]))
    er=[(j[:4],r['erro']) for j,r in Q if 'erro' in r];print('erros',len(er));[print(*x) for x in er[:6]]
    print('sem poligonos:',[j[3] for j,r in Q if 'erro' not in r and not r['tri']])
    # armas repetidas entre arquivos do mesmo personagem: fica so a primeira
    V=set();q=0
    for f in sorted(glob.glob(D+'/armas/*.glb'),key=lambda p:(any(c in os.path.basename(p) for c in('BARRETT2','BARRETT3','BARRETT4','VINSENT2','VINSENT3','HICLOUD')),p)):
        h=hashlib.md5(rend.Doc(f).b).digest()
        if h in V:os.remove(f);os.remove(f'{D}/previas/armas/{os.path.basename(f)[:-4]}.png');q+=1
        V.add(h)
    print('armas repetidas removidas:',q);return Q,dup
