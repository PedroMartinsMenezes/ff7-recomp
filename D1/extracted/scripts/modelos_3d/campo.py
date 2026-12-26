import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fm import *
import glb,numpy as np
from PIL import Image
from batalha import rgba
DIV=float(os.environ.get('DIV','128'))
_t=lzs(open(O+'FIELD.TDB','rb').read());_io,_po=u32(_t,8),u32(_t,12)
def face(k):return np.frombuffer(_t,'<u2',256,_io+512*k).reshape(32,8)
def eye(i):return 8*i if i<10 else 80+2*(i-10)
class VR:
    def __init__(s,b,h,cid):
        s.v=np.zeros((512,1024),'<u2');s.w={};s.c={}
        if b is not None:
            q=h+u32(b,h+8)
            if q+8<=len(b) and u32(b,q+4)<64:
                for i in range(u32(b,q+4)):
                    w,hh,x,y,of=struct.unpack_from('<4HI',b,q+8+12*i)
                    if w and hh and x+w<=1024 and y+hh<=512 and q+of+w*hh*2<=len(b):
                        s.v[y:y+hh,x:x+w]=np.frombuffer(b,'<u2',w*hh,q+of).reshape(hh,w);
                        if hh<=16:s.w[x,y]=w
        if cid<33:
            e=eye(cid);s.v[256:288,768:776]=face(e);s.v[256:288,776:784]=face(e)
            m=e+(5 if cid<10 else 1);s.v[416:448,768:776]=face(m);s.v[480,320:336]=np.frombuffer(_t,'<u2',16,_po+32*cid)
    def tex(s,st):
        """st: 4 bytes tipo,tpage,clut"""
        k=st[1:]+bytes([st[0]&0xf0])
        if k not in s.c:
            tp=st[1];cl=u16(st,2);cx,cy=(cl&63)*16,cl>>6&511;px,py=(tp&15)*64,(tp>>4&1)*256
            b8=st[0]&0x40
            if b8:
                a=s.v[py:py+256,px:px+128];ix=np.zeros((256,256),'u1');z=a.astype('<u2').tobytes();z=np.frombuffer(z,'u1').reshape(256,-1);ix[:,:z.shape[1]]=z;pal=s.v[cy,cx:cx+256]
            else:
                a=s.v[py:py+256,px:px+64];z=np.frombuffer(a.astype('<u2').tobytes(),'u1').reshape(256,-1);ix=np.zeros((256,256),'u1');ix[:,0:2*z.shape[1]:2]=z&15;ix[:,1:2*z.shape[1]:2]=z>>4;pal=s.v[cy,cx:cx+16]
            pal=np.concatenate([pal,np.zeros(256,'<u2')])[:256]
            s.c[k]=('rosto' if tp==0x1c and cl==0x7814 else f'textura_{tp:02x}_{cl:04x}',Image.fromarray(rgba(pal.astype('<u2').tobytes())[ix]))
        return s.c[k]
def sh(c,s):return tuple(min(255,int(x*s/DIV)) for x in c)
def geo(b,s,nb,np_,vr):
    ms={}
    for k in range(np_):
        P=b[s+4*nb+32*k:s+4*nb+32*k+32];V,T,C,F,_,off,o=part(b,P);q=0;G=[]
        for kind,n,d in F:
            I=tuple(d[:n])
            if kind=='g':G.append((I,None,[sh(d[4+4*j:7+4*j],d[7+4*j]) for j in range(n)],None))
            elif kind=='m':G.append((I,None,[tuple(d[4:7])]*n,None))
            else:
                ti=d[4+4*n:] if kind=='tg' else d[8:12];uv=[T[x] if x<len(T) else (0,0) for x in ti[:n]]
                cs=[sh(d[4+4*j:7+4*j],d[7+4*j]) for j in range(n)] if kind=='tg' else [(255,255,255)]*n
                st=b[o+off[2]+4*(C[q]&15):o+off[2]+4*(C[q]&15)+4];q+=1;G.append((I,uv,cs,st))
        if P[1] in ms:
            v0,f0=ms[P[1]];ms[P[1]]=(v0+V,f0+[(tuple(x+len(v0) for x in f[0]),)+f[1:] for f in G])
        else:ms[P[1]]=(V,G)
    def tx(f):
        if f[1] is None:return ('cor',None,None,1.,None)
        k,im=vr.tex(f[3]);return (k,im,'MASK',1.,[((u+.5)/256,(v+.5)/256) for u,v in f[1]])
    B=[struct.unpack_from('<hBB',b,s+4*i) for i in range(nb)]
    return [(-1 if p==255 else p,l) for l,p,_ in B],ms,tx
def fanim(b,h,bones):
    """h: offset do cabecalho de 16 bytes"""
    nf,nb,nt,ns,nr,oT,oS,oR,p=struct.unpack_from('<HBBBBHHHI',b,h);p&=0xffffff
    if nb!=len(bones) or nf==0:return None
    pos=[];ex={};rot=np.zeros((nf,nb,3),int)
    Tr=[struct.unpack_from(f'<{nf}h',b,p+oT+2*nf*k) for k in range(nt)];St=struct.unpack_from(f'<{ns}h',b,p+oS)
    Ro=[b[p+oR+nf*k:p+oR+nf*(k+1)] for k in range(nr)]
    for i in range(nb):
        d=b[p+4+8*i:p+12+8*i];fl=d[0]
        for a in range(3):
            rot[:,i,a]=[x*16 for x in Ro[d[1+a]]] if fl>>a&1 else d[1+a]*16
        t=np.zeros((nf,3));t[:,2]=bones[i][1];use=i==0
        for a in range(3):
            v=d[4+a]
            if fl>>(4+a)&1:t[:,a]+=Tr[v];use=True
            elif v!=255:t[:,a]+=St[v];use=True
        if i==0:pos=t
        elif use:ex[i]=t
    return pos,rot,ex
