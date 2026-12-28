import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from batalha import *
import caminhos
M=caminhos.ORIGINAL+'MAGIC/'
def abre(f):
    r=open(M+f,'rb').read();return lzs(r) if is_lzs(r) else r
def conteiner(d):
    """acha dentro do programa da magia o bloco no formato dos inimigos: contador, deslocamentos, esqueleto, animacoes e textura"""
    for p in range(0,len(d)-24,4):
        c=u32(d,p)
        if not 2<=c<=14 or u32(d,p+4)!=4+4*c:continue
        o=[u32(d,p+4+4*i) for i in range(c)];t=p+o[-1]
        if any(a>=b or a&3 for a,b in zip(o,o[1:])) or t+12>len(d) or u32(d,t)!=16:continue
        n=u32(d,p+o[0])
        if 1<=n<=80 and u32(d,p+o[0]+4)==0:return d[p:],c,o+[len(d)-p]
def esqueleto(f,out,name):
    """modelo articulado de uma magia ou invocacao"""
    d=abre(f)
    if u32(d,0)==2 and u32(d,4)==3:                      # KNIGHT*.LZS: esqueleto e uma animacao, em palavras de 4 bytes
        b,q=d,u32(d,8)*4;B=skel(b,12);nb=len(B);a=bytearray(b[q:]);a[0:2]=struct.pack('<H',4000)
        fr=anim(bytes(a),nb)[0]                         # o contador do arquivo so cobre o inicio; vai ate acabarem os dados
        tx=Tex(b'\0'*64,0);ms={i:mesh(b,12+x[2])[:2] for i,x in enumerate(B) if x[2]}
        tri=glb.build(out,name,[(-1,0)]+[(x[0],B[x[0]][1]) for x in B[1:]],ms,tx,[('anim_00',[f[0] for f in fr],np.array([f[1] for f in fr]).reshape(len(fr),nb,3),{})])
        return dict(tri=tri,anims=1,ossos=nb,textura=sum(f[1] is not None for V,F in ms.values() for f in F))
    r=conteiner(d);assert r,('sem modelo',f);return convert(r,out,name)
def malhas(d):
    """malhas soltas no formato de batalha, por leitura estrita -> [(inicio, V, F)]"""
    R=[];p=0;n=len(d);U=struct.unpack_from
    while p<n-24:
        v=U('<I',d,p)[0]
        if not v or v&7 or not 24<=v<0x4000 or p+v+20>n:p+=4;continue
        q=p+4+v;t=0;ok=True
        for z,k in((16,3),(20,4),(20,3),(24,4)):          # percorre os 4 contadores antes de ler tudo
            if q+4>n:ok=False;break
            c=U('<H',d,q)[0];q+=4
            if q+c*z>n or c>2000:ok=False;break
            for i in range(c):
                x=U('<%dH'%k,d,q+i*z)
                if max(x)>=v or any(a&7 for a in x) or len(set(x))<3:ok=False;break
            if not ok:break
            q+=c*z;t+=c
        if ok and t>=2:
            try:V,F,e,x=mesh(d,p)
            except Exception:p+=4;continue
            if max(max(f[0]) for f in F)>=len(V)-2 and len(set(V))>=4:R.append((p,V,F));p=e&~3;continue
        p+=4
    return R
# programas que carregam texturas de outro arquivo
JUNTO={'ALEX':['ALEX1'],'KNIGHTS':['KNIGHT1','KNIGHT15'],'KUJATA':['KUJATA1'],'ODIN1':['ODIN1'],'ODIN2':['ODIN1'],'TIFA':['TIFATIFA'],'TUPON':['TUPON1'],'LASBOSS':['LASTBOSS'],
 'VAHAMUT':['VAHAMUT1'],'VAHAMUT0':['VAHA0_1','VAHA0_2','VAHA0_3','VAHA0_4','VAHA0_5'],'VAHAMUT2':['VAHA2_1','VAHA2_2'],'VAHA0_2':['VAHA0_3','VAHA0_4','VAHA0_5'],'VAHA0_4':['VAHA0_2','VAHA0_3','VAHA0_5']}
class TexMagia:
    """textura das malhas soltas: procura, entre as imagens do programa, a que tem a paleta e a pagina pedidas"""
    def __init__(s,fontes):s.T=[t for d in fontes for t in tims(d)];s.c={};s.falta=0
    def pagina(s,cl,tp):
        cx,cy=(cl&63)*16,cl>>6&511;px,py=(tp&15)*64,(tp>>4&1)*256;m=tp>>7&3
        for _,b,c,(x,y,w,h),d,_ in s.T:
            if m>1 or b!=m or not c or not(c[3]<=cx<c[3]+c[1] and c[4]<=cy<c[4]+c[2]) or x>=px+(64,128)[m] or x+w<=px or y>=py+256 or y+h<=py:continue
            v=np.zeros((512,1024),'<u2');v[y:y+h,x:x+w]=np.frombuffer(d,'<u2',w*h).reshape(h,w)
            a=np.frombuffer(v[py:py+256,px:px+(64,128)[m]].tobytes(),'u1').reshape(256,-1)
            if m==0:a=np.stack([a&15,a>>4],2).reshape(256,-1)
            p=np.frombuffer(c[0],'<u2').reshape(c[2],c[1])[cy-c[4],cx-c[3]:];p=np.concatenate([p,np.zeros(256,'<u2')])[:256].astype('<u2');q=rgba(p.tobytes())
            if tp>>5&3==1:                                # soma de luz: preto nao aparece
                z=p>>15==1;q[z,3]=q[z,:3].max(1)
            i=Image.fromarray(a[:,:256].astype('u1')).convert('L');i.putpalette(q[:(16,256)[m]].tobytes(),'RGBA');return i
    def __call__(s,f):
        if f[1] is None:return ('cor',None,None,1.,None)
        k=(f[3],f[4])
        if k not in s.c:s.c[k]=s.pagina(*k)
        if s.c[k] is None:s.falta+=1;return ('sem_textura',None,'BLEND',.5,None)
        a=np.asarray(s.c[k].convert('RGBA'))[...,3];return (f'textura_{f[4]:03x}_{f[3]:04x}',s.c[k],'BLEND' if ((a>0)&(a<255)).any() else 'MASK',1.,[((u+.5)/256,(v+.5)/256) for u,v in f[1]])
def soltas(f,out,name):
    """malhas que nao pertencem ao modelo articulado, lado a lado (as coordenadas de cada malha sao as originais)"""
    d=abre(f);r=conteiner(d);a=len(d)-len(r[0]) if r else 0;b=a+r[2][1] if r else 0;L=[];vi=set()
    for p,V,F in malhas(d):
        k=repr((V,F))
        if a<=p<b or k in vi:continue
        vi.add(k);L.append((p,V,F))
    if not L:return dict(tri=0)
    tx=TexMagia([d]+[abre(x+'.LZS') for x in JUNTO.get(f[:-4],[])]);P=[];L=[(p,V,F,np.array(V,float)@glb.C/500) for p,V,F in L]
    L.sort(key=lambda m:(-np.ptp(m[3],0).max(),m[0]));lg=max(np.ptp(L[0][3],0)[0],sum(np.ptp(m[3],0)[0]*np.ptp(m[3],0)[2] for m in L)**.5*1.3);x=z=fd=0
    for p,V,F,W in L:
        lo,hi=W.min(0),W.max(0);e=hi-lo;g=.1*e.max()
        if x and x+e[0]>lg:x=0;z+=fd;fd=0
        P.append((f'malha_{p:05x}',V,F,[round(float(t),4) for t in(x-lo[0],-lo[1],z-lo[2])]));x+=e[0]+g;fd=max(fd,e[2]+g)
    t=glb.static(out,name,P,tx,dbl=True);return dict(tri=t,malhas=len(P),sem_textura=tx.falta)
