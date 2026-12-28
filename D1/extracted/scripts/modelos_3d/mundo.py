"""Mapa-mundi: personagens e veiculos (WM?.BSZ, WM*.TXZ) e terreno (WM?.MAP)."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fm import *
import campo as K,glb,hashlib
import numpy as np
from PIL import Image
from batalha import rgba
W=caminhos.ORIGINAL+'WORLD/'
def blocos():
    """[(arquivo, dados, inicio do bloco de modelos)]"""
    R=[]
    for f in sorted(glob.glob(W+'*.BSZ')):R.append((os.path.basename(f),lzs(open(f,'rb').read()),12))
    for f in sorted(glob.glob(W+'*.TXZ')):
        n=os.path.basename(f)
        if n[3]!='S':R.append((n,lzs(open(f,'rb').read()),0x34))
    return R
def modelos(d,h):
    """copia com os ponteiros de memoria trocados por posicoes no arquivo, e o que ha em cada modelo"""
    b=bytearray(d);n,base=u32(d,h),u32(d,h+4)-h-12;R=[]
    for i in range(n):
        e=h+12+36*i;nb,np_,na=d[e+2:e+5];s=u32(d,e+28)-base
        assert u16(d,e+24)==4*nb and u16(d,e+26)==4*nb+32*np_
        for q in [s+4*nb+32*k+24 for k in range(np_)]+[s+4*nb+32*np_+16*k+12 for k in range(na)]:struct.pack_into('<I',b,q,u32(d,q)-base)
        R.append((s,nb,np_,na))
    return bytes(b),R
def vram(d,h):
    v=K.VR(None,0,99);q=h+u32(d,h+8)
    for i in range(u32(d,q+4)):
        w,hh,x,y,o=struct.unpack_from('<4HI',d,q+8+12*i);v.v[y:y+hh,x:x+w]=np.frombuffer(d,'<u2',w*hh,q+o).reshape(hh,w)
    return v
def modelo(b,m,vr,out,name):
    s,nb,np_,na=m;bo,ms,tx=K.geo(b,s,nb,np_,vr);A=[]
    for q in range(na):
        x=K.fanim(b,s+4*nb+32*np_+16*q,bo)
        if x:A.append((f'anim_{q:02d}',)+x)
    return dict(tri=glb.build(out,name,bo,ms,tx,A,30),anims=len(A),ossos=nb)
def chave(b,m,vr):
    s,nb,np_,na=m;h=hashlib.md5()
    for k in range(np_):
        P=b[s+4*nb+32*k:s+4*nb+32*k+32];V,T,C,F,end,off,o=part(b,P);h.update(b[o:o+end]+P[1:2])
        for q in range(P[12]):
            im=vr.tex(b[o+off[2]+4*q:o+off[2]+4*q+4])[1];U=np.array(T).reshape(-1,2)
            h.update(im.crop((int(U[:,0].min()),int(U[:,1].min()),int(U[:,0].max())+1,int(U[:,1].max())+1)).tobytes())
    return h.hexdigest()
# ---- terreno
MAPAS={'superficie':('WM0.MAP','WM0.TXZ',9,63),'fundo_do_mar':('WM2.MAP','WMB.TXZ',3,12),'grande_geleira':('WM3.MAP','WMC.TXZ',2,4)}
# blocos que substituem outros no decorrer da historia (achados pela semelhanca entre as malhas)
TROCA={63:50,64:41,65:42,66:60,67:47,68:48}
def blocos_terreno(f):
    m=open(W+f,'rb').read();R=[]
    for s in range(len(m)//0xB800):
        L=[]
        for i in range(16):
            d=lzs(m,s*0xB800+u32(m,s*0xB800+4*i));nt,nv=struct.unpack_from('<2H',d);assert len(d)==4+12*nt+16*nv
            t=np.frombuffer(d,'u1',12*nt,4).reshape(-1,12);v=np.frombuffer(d,'<i2',4*nv,4+12*nt).reshape(-1,4)[:,:3].astype(int);assert t[:,:3].max()<nv
            L.append((t,v+[8192*(i%4),0,8192*(i//4)]))
        R.append(L)
    return R
tid=lambda t:(t[:,10]|t[:,11].astype(int)<<8)&511
def texturas(R,f):
    """{numero: (imagem RGBA recortada, u0, v0)}"""
    b=lzs(open(W+f,'rb').read());s=u32(b,12);v=np.zeros((512,1024),'<u2');p=s+0x804;B={}
    while p+12<=len(b):
        L,x,y,w,h=struct.unpack_from('<IHHHH',b,p)
        if L!=12+w*h*2 or not w or x+w>1024 or y+h>512:break
        v[y:y+h,x:x+w]=np.frombuffer(b,'<u2',w*h,p+12).reshape(h,w);p+=L
    for L in R:
        for t,_ in L:
            T=tid(t)
            for j in np.unique(T):
                e=t[T==j];q=[int(e[:,4:10:2].min()),int(e[:,5:10:2].min()),int(e[:,4:10:2].max()),int(e[:,5:10:2].max())];o=B.get(int(j),q)
                B[int(j)]=[min(o[0],q[0]),min(o[1],q[1]),max(o[2],q[2]),max(o[3],q[3])]
    O={}
    for j,(a0,b0,a1,b1) in B.items():
        c,t=u16(b,s+4+4*j),u16(b,s+6+4*j);y=(t>>4&1)*256;m=t>>7&3;pg=v[y:y+256,(t&15)*64:(t&15)*64+(64 if m==0 else 128)].astype('<u2').tobytes();a=np.frombuffer(pg,'u1').reshape(256,-1)
        if m==0:a=np.stack([a&15,a>>4],2).reshape(256,-1)
        O[j]=(rgba(v[c>>6&511].tobytes())[(c&63)*16+a[b0:b1+1,a0:a1+1].astype(int)],a0,b0)
    return O
def atlas(X):
    """junta as texturas em uma imagem so, com borda repetida de 1 ponto"""
    I=sorted(X.items(),key=lambda k:(-k[1][0].shape[0],k[0]));ar=sum((i.shape[0]+2)*(i.shape[1]+2) for _,(i,_,_) in I);Wd=64
    while Wd*Wd<ar*1.1 or Wd<max(i.shape[1] for _,(i,_,_) in I)+2:Wd*=2
    P={};x=y=hh=0
    for j,(i,a,b) in I:
        h,w=i.shape[0]+2,i.shape[1]+2
        if x+w>Wd:x=0;y+=hh;hh=0
        P[j]=(x+1-a,y+1-b);hh=max(hh,h);x+=w
    H=64
    while H<y+hh:H*=2
    A=np.zeros((H,Wd,4),'u1')
    for j,(i,a,b) in I:q,r=P[j][0]+a-1,P[j][1]+b-1;A[r:r+i.shape[0]+2,q:q+i.shape[1]+2]=np.pad(i,((1,1),(1,1),(0,0)),'edge')
    return Image.fromarray(A),P
def terreno(out,partes,TX,escala=1/500):
    """partes: [(nome do bloco, malhas, coluna, linha)] -> um no por bloco"""
    us={int(j) for _,L,_,_ in partes for t,_ in L for j in np.unique(tid(t))};im,P=atlas({j:TX[j] for j in us});Wd,H=im.size;PX=np.zeros((512,2))
    for j,q in P.items():PX[j]=q
    g=glb.GLB();opaco=np.asarray(im)[...,3].min()==255 or not any((TX[j][0][...,3]==0).any() for j in us)
    if opaco:im=im.convert('RGB')
    mt=g.mat('terreno',g.tex(im,'terreno'),None if opaco else 'MASK');n=0
    for nome,L,c,l in partes:
        pos=np.concatenate([v[t[:,:3]] for t,v in L]).reshape(-1,3)+[32768*c,0,32768*l];uv=np.concatenate([t[:,4:10].reshape(-1,3,2)+PX[tid(t)][:,None] for t,_ in L]).reshape(-1,2)
        k,ix=np.unique(np.c_[pos,uv].astype('i4'),axis=0,return_inverse=True);ix=ix.reshape(-1,3)[:,::-1]
        ix=ix[(ix[:,0]!=ix[:,1])&(ix[:,1]!=ix[:,2])&(ix[:,0]!=ix[:,2])];n+=len(ix)
        at={'POSITION':g.acc(np.round(k[:,:3]*escala,6).astype('f4'),'VEC3',34962,True),'TEXCOORD_0':g.acc(((k[:,3:]+.5)/[Wd,H]).astype('f4'),'VEC2',34962)}
        g.j.setdefault('meshes',[]).append({'name':nome,'primitives':[{'attributes':at,'indices':g.acc(ix.reshape(-1).astype('u2' if len(k)<65536 else 'u4'),'SCALAR',34963),'material':mt}]})
        g.j['nodes'].append({'name':nome,'mesh':len(g.j['meshes'])-1});g.j['scenes'][0]['nodes'].append(len(g.j['nodes'])-1)
    g.save(out);return n
