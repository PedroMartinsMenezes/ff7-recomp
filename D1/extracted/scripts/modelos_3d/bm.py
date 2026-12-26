import sys,struct,os,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ff7 import *
def s16(b,o):return struct.unpack_from('<h',b,o)[0]
def mesh(b,p):
    """-> verts, faces[(idx tuple, uvs|None, cols|None, clut, tpage, extra)], end"""
    n=u32(b,p);assert n%8==0 and n<0x8000,('nv',n);p+=4
    V=[struct.unpack_from('<3h',b,p+i) for i in range(0,n,8)];p+=n;F=[]
    ix=lambda q,c:tuple(x>>3 for x in struct.unpack_from(f'<{c}H',b,q))
    c,tp=struct.unpack_from('<2H',b,p);p+=4
    for i in range(c):
        u=b[p:p+16];F.append((ix(p,3),[(u[8],u[9]),(u[12],u[13]),(u[14],u[15])],None,u16(u,10),tp,u16(u,6)));p+=16
    c,x=struct.unpack_from('<2H',b,p);p+=4
    for i in range(c):
        u=b[p:p+20];F.append((ix(p,4),[(u[8],u[9]),(u[12],u[13]),(u[14],u[15]),(u[16],u[17])],None,u16(u,10),tp,u16(u,18)));p+=20
    c,x2=struct.unpack_from('<2H',b,p);p+=4
    for i in range(c):
        F.append((ix(p,3),None,[tuple(b[p+8+4*k:p+11+4*k]) for k in range(3)],b[p+11],tp,u16(b,p+6)));p+=20
    c,x3=struct.unpack_from('<2H',b,p);p+=4
    for i in range(c):
        F.append((ix(p,4),None,[tuple(b[p+8+4*k:p+11+4*k]) for k in range(4)],b[p+11],tp,0));p+=24
    for f in F:assert max(f[0])<len(V) ,('idx',f[0],len(V))
    return V,F,p,(x,x2,x3)
class Bits:
    def __init__(s,b):s.v=int.from_bytes(b,'big');s.n=len(b)*8;s.p=0
    def u(s,k):
        s.p+=k
        if s.p>s.n:raise EOFError
        return s.v>>(s.n-s.p)&((1<<k)-1)
    def s(s,k):
        v=s.u(k);return v-(1<<k) if v>>(k-1) else v
def anim(b,nb):
    nf,sz,key=struct.unpack_from('<HHB',b,0)
    r=Bits(b[5:5+sz]);w=12-key
    pos=[r.s(16) for _ in range(3)];rot=[r.u(w)<<key for _ in range(nb*3)]
    fr=[(tuple(pos),tuple(rot))];
    for f in range(nf-1):
        try:
            pos=[a+(r.s(16) if r.u(1) else r.s(7)) for a in pos];nr=[]
            for a in rot:
                if r.u(1):
                    t=r.u(3)
                    if t==0:d=-1
                    elif t==7:d=r.s(w)
                    else:
                        d=r.s(t);h=1<<(t-1);d=d-h if d<0 else d+h
                    a=a+(d<<key)
                nr.append(a)
            rot=nr;fr.append((tuple(pos),tuple(rot)))
        except EOFError:break
    return fr,nf,r.n-r.p,sz
def load(p):
    b=lzs(open(p,'rb').read());c=u32(b);o=[u32(b,4+4*i) for i in range(c)]+[len(b)]
    return b,c,o
def skel(b,base):
    n=u32(b,base);B=[]
    for i in range(n+1):
        par,ln,off=struct.unpack_from('<hhI',b,base+4+8*i);B.append([par,ln,off])
    return B
