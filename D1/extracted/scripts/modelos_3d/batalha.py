import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bm import *
import glb
from PIL import Image
import numpy as np
def rgba(d):
    a=np.frombuffer(d,'<u2').astype('u4');o=np.zeros((len(a),4),'u1')
    for k in range(3):v=a>>(5*k)&31;o[:,k]=v<<3|v>>2
    o[:,3]=np.where(a==0,0,255);return o
class Tex:
    def __init__(s,b,p):
        s.ok=False;f=u32(b,p+4);s.bpp=f&7
        if not f&8:return
        q=p+8;L,s.cx,s.cy,s.cw,s.ch=struct.unpack_from('<IHHHH',b,q);s.cl=rgba(b[q+12:q+12+s.cw*s.ch*2]).reshape(s.ch,s.cw,4);q+=L
        L,s.x,s.y,s.w,s.h=struct.unpack_from('<IHHHH',b,q)
        if s.w*s.h==0:return
        d=np.frombuffer(b[q+12:q+12+s.w*s.h*2],'u1')
        if s.bpp==0:d=np.stack([d&15,d>>4],1).reshape(-1)
        s.im=d.reshape(s.h,-1);s.ok=True;s.c={}
    def __call__(s,f):
        if f[1] is None:
            semi=f[3]&2;return ('cor_translucida' if semi else 'cor',None,'BLEND' if semi else None,.5 if semi else 1.,None)
        if not s.ok:return None
        cl,tp=f[3],f[4];uv=[((u+.5)/256,(v+.5)/256) for u,v in f[1]]
        k=(cl,tp)
        if k not in s.c:
            row=(cl>>6)-s.cy;col=(cl&63)*16-s.cx
            if not 0<=row<s.ch:row=0
            pal=s.cl[row];n=256 if s.bpp else 16;pal=np.vstack([pal[max(col,0):],np.zeros((256,4),'u1')])[:n]
            px=(tp&15)*64;py=(tp>>4&1)*256;m=4 if s.bpp==0 else 2;pg=np.zeros((256,256,4),'u1')
            ox=(s.x-px)*m;oy=s.y-py;src=pal[s.im]
            H,W=src.shape[:2];x0,y0=max(ox,0),max(oy,0);x1,y1=min(ox+W,256),min(oy+H,256)
            if x1>x0 and y1>y0:pg[y0:y1,x0:x1]=src[y0-oy:y1-oy,x0-ox:x1-ox]
            s.c[k]=(f'textura_{tp:02x}_{cl:04x}',Image.fromarray(pg))
        return s.c[k]+('MASK',1.,uv)
def convert(p,out,name,weapon_dir=None):
    b,c,o=load(p) if isinstance(p,str) else p;p=p if isinstance(p,str) else 'MAGIA';B=skel(b,o[0]);nb=len(B);inf=dict(tri=0,anims=0,ossos=nb,armas=0)
    kind=[]
    for i in range(c):
        a=b[o[i]:o[i+1]]
        kind.append('-' if len(a)<=4 else 'T' if a[:4]==b'\x10\0\0\0' and i>1 else 'W' if i>1 and a[:6]==b'\0'*6 and a[6:8] in(b'\xe7\xff',b'\xe9\xff') else 'A')
    t=kind.index('T',2);tx=Tex(b,o[t]);we=[i for i in range(2,c) if kind[i]=='W'];lim=min([t]+we)
    ms={i:mesh(b,o[0]+x[2])[:2] for i,x in enumerate(B) if x[2]}
    bones=[(-1,0)]+[(x[0],B[x[0]][1]) for x in B[1:]]
    an=[];half=(lim-2)//2 if os.path.basename(p).startswith('ENEMY') else 52
    for i in range(2,2+(half if we else lim-2)):
        if kind[i]!='A':continue
        a=b[o[i]:o[i+1]]
        try:fr=anim(a,nb)[0]
        except EOFError:continue
        pos=[f[0] for f in fr];ro=np.array([f[1] for f in fr]).reshape(len(fr),nb,3);ex={}
        if we:
            r2=np.zeros((len(fr),1,3),int);p2=np.array(pos)
            if i+half<lim and kind[i+half]=='A':
                try:
                    w=anim(b[o[i+half]:o[i+half+1]],1)[0]
                    if len(w)!=len(fr):inf['dif']=inf.get('dif',0)+1
                    w=(w+[w[-1]]*len(fr))[:len(fr)];p2=np.array([f[0] for f in w]);r2=np.array([f[1] for f in w]).reshape(-1,1,3)
                except EOFError:inf['arma_sem_anim']=1
            else:inf['semarma']=inf.get('semarma',0)+1
            ex={nb:p2};ro=np.concatenate([ro,r2],1)
        an.append((f'anim_{i-2:02d}',pos,ro,ex))
    wm=[]
    for i in we:
        off=skel(b,o[i])[0][2];wm.append(mesh(b,o[i]+off)[:2])
    if wm:bones.append((-1,0));ms[nb]=wm[0]
    inf['anims']=len(an);inf['armas']=len(wm);inf['tri']=glb.build(out,name,bones,ms,tx,an)
    if weapon_dir and len(wm)>1:
        seen=set()
        for k,w in enumerate(wm):
            if repr(w) in seen:continue
            seen.add(repr(w));tx.c={};glb.build(f'{weapon_dir}/{name}_arma_{k+1:02d}.glb',f'{name}_arma_{k+1:02d}',[(-1,0)],{0:w},tx,[])
    return inf
def stage(p,out,name):
    b,c,o=load(p);t=c-1;tx=Tex(b,o[t]);P=[];fant=0
    for i in range(1,t):
        V,F=mesh(b,o[i])[:2]
        if len(V)<=4 and min(abs(x) for v in V for x in v[:2])>32000:fant+=1;continue
        ext=max(abs(v[k]) for v in V for k in(0,2));P.append((('parte' if ext<=25000 else 'ceu' if min(v[1] for v in V)<-3000 else 'chao')+f'_{i:02d}',V,F))
    return dict(perto=sum(len(p[2]) for p in P if p[0][0]=='p'),partes=len(P),fantasmas=fant,tri=glb.static(out,name,P,tx))
