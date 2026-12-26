import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ff7 import *
import glob
import caminhos
O=caminhos.ORIGINAL+'FIELD/'
def part(b,P):
    nv,nt,a,c,d,e,f,g,h,i=P[2:12];nctl,oV,oT,oS,oC,_=struct.unpack_from('<6H',P,12);o=u32(P,24)&0xffffff
    V=[struct.unpack_from('<3h',b,o+4+8*k) for k in range(nv)];p=o+oV;F=[]
    T=[(b[o+oT+2*k],b[o+oT+2*k+1]) for k in range(nt)];C=list(b[o+oC:o+oC+a+c+d+e])
    for n,k,sz,kind in((a,4,24,'tg'),(c,3,20,'tg'),(d,4,12,'tf'),(e,3,12,'tf'),(f,3,8,'m'),(g,4,8,'m'),(h,3,16,'g'),(i,4,20,'g')):
        for _ in range(n):F.append((kind,k,b[p:p+sz]));p+=sz
    return V,T,C,F,p-o,(oV,oT,oS,oC),o
def bcx(f):
    b=lzs(open(f,'rb').read());h=u32(b,4);nb,np,na=b[h+2:h+5];return b,h+36,nb,np,na,0
def models_bsx(f):
    b=lzs(open(f,'rb').read());h=u32(b,4);R=[]
    if h+16>len(b):return b,h,R
    for i in range(u32(b,h+4)):
        e=h+16+48*i;R.append(dict(id=b[e],f1=b[e+1],scale=u16(b,e+2),sk=e+u32(b,e+4),nb=b[e+23],nbi=(b[e+18],b[e+19]),raw=b[e:e+48]))
    return b,h,R
