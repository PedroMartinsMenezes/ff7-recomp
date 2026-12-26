"""Todas as demais imagens: menus, texturas, telas, mapa-mundi.  Uso interno: texturas.py ORIGINAL SAIDA"""
import sys,os,glob,collections,subprocess,zlib,tempfile,shutil; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import caminhos
from ff7 import *; from img import *
from multiprocessing import Pool
O,X=sys.argv[1:3];D=X+'/imagens'
def emit(t,path):
    """write one TIM with every distinct, non-empty palette"""
    _,bpp,cl,(x,y,w,h),px,_=t;a=np.frombuffer(px,'<u2').reshape(h,w);os.makedirs(os.path.dirname(path),exist_ok=True)
    if bpp>=2:
        if bpp==3: return 0
        save(rgba(a),path+'.png');return 1
    i=idx(a,bpp);n=16 if bpp==0 else 256
    if cl is None: P=[np.array([k*31//(n-1)*0x421|0x8000 for k in range(n)])]
    else:
        c=np.frombuffer(cl[0],'<u2');P=[];S=set()
        if len(c)%n: c=np.concatenate([c,np.zeros(n-len(c)%n,'<u2')])
        for k in range(0,len(c),n):
            q=c[k:k+n];kb=q[np.unique(i)].tobytes()
            if kb in S or not (q&0x7fff).any(): continue
            S.add(kb);P.append(q)
        if not P: P=[c[:n]]
    for k,q in enumerate(P): save(rgba(q)[i],path+(f'_pal{k:02d}' if len(P)>1 else '')+'.png')
    return len(P)
def nested(f,d):
    """(suffix, blob) pairs"""
    r=[];n=os.path.basename(f)
    if n in('STAFF.BIN','STAFF2.BIN','OPENING.BIN'):
        P=list(struct.unpack_from(f'<{u32(d)//4}I',d))+[len(d)]
        for i in range(len(P)-1):
            s=d[P[i]:P[i+1]]
            if s[:4]!=b'AKAO' and len(s)>8 and 0<=len(s)-4-u32(s)<=8: r.append((f'_{i:02d}',lzs(s)))
        return r
    if n=='CONDOR2.LZS': return []
    if n=='CONDOR1.LZS': return [('_e_2',lzs(d)+lzs(open(f.replace('R1','R2'),'rb').read()))]
    if is_lzs(d): r.append(('',lzs(d)))
    elif 'SCENE' not in f:
        p=0
        while (p:=d.find(b'\x1f\x8b\x08\0',p))>=0:
            try:q,e=gz(d,p);r.append((f'_gz{len(r)}',q));p=e
            except zlib.error:p+=1
    return r or [('',d)]
def one(f):
    d=open(f,'rb').read();g=os.path.relpath(f,O);n=os.path.splitext(g)[0];c=0;nt=0
    cat=g.split('/')[0]
    dst={'MENU':'menu','INIT':'menu','MAGIC':'magias','MINI':'minigames','MOVIE':'telas','BATTLE':'batalha','WORLD':'mapa_mundi'}.get(cat,'inimigos_e_personagens' if cat[:5]=='ENEMY' else 'cenarios_de_batalha' if cat[:5]=='STAGE' else 'outros')
    for sfx,b in nested(f,d):
        T=tims(b);nt+=len(T)
        bn=os.path.basename(n);od=bn=='ODIN1'  # ODIN1.BIN e ODIN1.LZS: nomes iguais
        if od: bn+='_'+f[-3:]
        for k,t in enumerate(T): c+=emit(t,f'{D}/{dst}/{bn}{sfx}'+(f'_t{k:02d}' if len(T)>1 or od else ''))
    return cat,g,nt,c
def raw16(b,w,name,order='<u2'):
    os.makedirs(os.path.dirname(f'{D}/{name}'),exist_ok=True);a=np.frombuffer(b[:len(b)//2//w*w*2],order).reshape(-1,w);i=rgba(a);i[...,3]=255;save(i,f'{D}/{name}.png')
def special():
    rd=lambda f:open(O+'/'+f,'rb').read();lg=[];os.makedirs(D+'/minigames',exist_ok=True)
    for i in range(9): raw16(lzs(rd(f'MOVIE/CHANGE{i}.LZS')),400,f'telas/CHANGE{i}')
    for i in(1,2,3): raw16(lzs(rd(f'MOVIE/DISK{i}.LZS')),400,f'telas/DISK{i}')
    raw16(lzs(rd('MOVIE/OVER.LZS')),576,'telas/OVER');raw16(lzs(rd('STARTUP/SCEAP.LZS')),640,'telas/SCEAP');raw16(gz(rd('BATTLE/TITLE.BIN'),0)[0][12:],320,'telas/TITLE','>u2')
    d=rd('MINI/CHOCOBO.DAT')
    for p,n in((0xc2000,'A'),(0xd0000,'B'),(0xe3000,'C'),(0x104800,'S')):
        v=np.frombuffer(lzs(d,p),'<u2').reshape(256,384);i=idx(v[:231],1)
        for y in(231,234,235,236): save(rgba(v[y,:256])[i],f'{D}/minigames/CHOCOBO_classe{n}_pal{y}.png')
    for p,n in((0x4c800,'1'),(0x97000,'2')):
        v=np.frombuffer(lzs(d,p),'<u2').reshape(256,256);save(rgba(v),f'{D}/minigames/CHOCOBO_vram{n}_16bpp.png')
    # field model textures
    b=lzs(rd('FIELD/FIELD.TDB'));nt,np_=u16(b,4),u16(b,6);io,po=u32(b,8),u32(b,12);os.makedirs(D+'/modelos_de_campo',exist_ok=True)
    A=np.zeros((((nt+15)//16)*32,512),'u1')
    for k in range(nt): A[k//16*32:k//16*32+32,k%16*32:k%16*32+32]=idx(np.frombuffer(b,'<u2',256,io+512*k).reshape(32,8),0)
    for k in range(np_): save(rgba(np.frombuffer(b,'<u2',16,po+32*k))[A],f'{D}/modelos_de_campo/FIELD_TDB_folha_pal{k:02d}.png')
    S={};c=0;dup=0;skip=[]
    for f in sorted(glob.glob(O+'/FIELD/*.BSX')):
        b=lzs(open(f,'rb').read());o=u32(b,4)
        if o+16>len(b): continue
        q=o+u32(b,o+8)
        if q+8>len(b): continue
        n=u16(b,q+4)
        if n==0: continue
        if n>=64: skip.append(os.path.basename(f));continue
        R=[]
        for i in range(n):
            w,h,x,y,of=struct.unpack_from('<4HI',b,q+8+12*i)
            if not w or not h or q+of+w*h*2>len(b): skip.append((os.path.basename(f),i,w,h));continue
            R.append((w,h,np.frombuffer(b,'<u2',w*h,q+of).reshape(h,w)))
        isc=[h==1 and w%16==0 for w,h,_ in R];k=0
        for i,(w,h,a) in enumerate(R):
            if isc[i]: continue
            cs=[j for j in range(i+1,len(R)) if isc[j]][:1] or [j for j in range(i) if isc[j]][-1:]
            if not cs: skip.append((os.path.basename(f),i,'sem clut'));continue
            cl=R[cs[0]][2][0];bpp=1 if len(cl)>16 else 0;ix=idx(a,bpp);pal=np.zeros(256,'<u2');pal[:len(cl)]=cl[:256]
            key=(a.tobytes(),cl.tobytes());k+=1
            if key in S: dup+=1;continue
            S[key]=1;save(rgba(pal)[ix],f'{D}/modelos_de_campo/{os.path.basename(f)[:-4]}_t{k-1:02d}.png');c+=1
    lg.append(('modelos de campo',c,'repetidas',dup,'puladas',skip))
    # world map
    os.makedirs(D+'/mapa_mundi/texturas',exist_ok=True);b=lzs(rd('WORLD/WM0.TXZ'));s=u32(b,12);v=np.zeros((512,1024),'<u2')
    def load(p,b,v):
        while p+12<=len(b):
            L,x,y,w,h=struct.unpack_from('<IHHHH',b,p)
            if L!=12+w*h*2 or x+w>1024 or y+h>512 or p+L>len(b) or not w: return
            v[y:y+h,x:x+w]=np.frombuffer(b,'<u2',w*h,p+12).reshape(h,w);p+=L
    load(s+0x804,b,v);m=rd('WORLD/WM0.MAP');bb={}
    for k in range(len(m)//0xb800):
        for i in range(16):
            r=lzs(m,k*0xb800+u32(m,k*0xb800+4*i));t=np.frombuffer(r,'u1',12*u16(r),4).reshape(-1,12);T=(t[:,10]|t[:,11].astype(int)<<8)&511
            for j in np.unique(T):
                e=t[T==j];q=bb.setdefault(int(j),[255,255,0,0]);q[0]=min(q[0],e[:,4:10:2].min());q[2]=max(q[2],e[:,4:10:2].max());q[1]=min(q[1],e[:,5:10:2].min());q[3]=max(q[3],e[:,5:10:2].max())
    for j,(a0,b0,a1,b1) in sorted(bb.items()):
        c,t=u16(b,s+4+4*j),u16(b,s+6+4*j);pg=idx(v[(t>>4&1)*256:(t>>4&1)*256+256,(t&15)*64:(t&15)*64+(64 if t>>7&3==0 else 128)],t>>7&3)
        a0,b0,a1,b1=map(int,(a0,b0,a1,b1));r=pg[b0:b1+1,a0:a1+1];save(rgba(v[(c>>6)&511][((c&63)*16+r)&1023]),f'{D}/mapa_mundi/texturas/wm0_{j:03d}.png')
    lg.append(('mundo',len(bb)))
    # MDEC stills
    for n in('OPENMV','FSHIP2','FSHIP2N'):
        b=rd(f'MOVIE/{n}.BIN');P=list(struct.unpack_from(f'<{u32(b)//4}I',b))+[len(b)];o=b''
        for k in range(len(P)-1):
            s=b[P[k]:P[k+1]];nc=(len(s)+2015)//2016
            for j in range(nc): o+=(b'\0'+b'\xff'*10+b'\0'+b'\0\0\0\2'+b'\1\1\x42\x80'*2+struct.pack('<IHHIIHHII4x',0x80010160,j,nc,k+1,len(s),320,224 if n=='OPENMV' else 128,0,0)[:32]+s[j*2016:j*2016+2016]).ljust(2352,b'\0')
        W=tempfile.mkdtemp();open(f'{W}/{n}.str','wb').write(o);os.makedirs(f'{D}/telas/{n}',exist_ok=True)
        r=subprocess.run([caminhos.ffmpeg(),'-loglevel','error','-y','-f','psxstr','-i',f'{W}/{n}.str',f'{D}/telas/{n}/%02d.png'],capture_output=True,text=True);shutil.rmtree(W);lg.append((n,len(P)-1,len(glob.glob(f'{D}/telas/{n}/*.png')),r.stderr[:200]))
    return lg
def go(a): return ('special',special()) if a is None else one(a)
if __name__=='__main__':
    F=[f for f in sorted(glob.glob(O+'/*/*')+[O+'/SCUS_941.63']) if not f.endswith(('.MOV','.STR','.MAP','.BOT','.MIM','.BSX','.ALL','.BCX','.TDB')) and not f.endswith('NULL1MIN.DAT') and '/FIELD/' not in f and '/SOUND/' not in f]
    F+=glob.glob(O+'/FIELD/*.X')+glob.glob(O+'/FIELD/*.BIN');C=collections.Counter();N=collections.Counter()
    with Pool(2) as p:
        for r in p.imap_unordered(go,[None]+F,4):
            if r[0]=='special': print(r[1]);continue
            C[r[0]]+=r[2];N[r[0]]+=r[3]
    print('TIMs',dict(C));print('PNGs',dict(N))
