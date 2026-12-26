import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fm import *
import collections,hashlib
from concurrent.futures import ProcessPoolExecutor
def job(f):
    n=os.path.basename(f)[:-4];r=[]
    try:b,h,R=models_bsx(f)
    except Exception as x:return [('err',n,repr(x))]
    tex=[]
    if h+16<=len(b):
        q=h+u32(b,h+8)
        if q+8<=len(b):
            k=u32(b,q+4)
            if k<64:tex=[struct.unpack_from('<4HI',b,q+8+12*i)[:4] for i in range(k)]
    for i,m in enumerate(R):
        w=m['raw'];nb,np,na=w[23],w[35],w[47];s=m['sk'];bad=0;uv=[];ct=collections.Counter()
        hs=hashlib.md5()
        for k in range(np):
            P=b[s+4*nb+32*k:s+4*nb+32*k+32]
            try:
                V,T,C,F,end,off,o=part(b,P)
                if end>min(off[1:]) or end+3<min(off[1:]):bad+=1
                for x in F:
                    if max(x[2][:x[1]])>=len(V) :bad+=1
                    ct[x[0]]+=1
                hs.update(b[o:o+end]);hs.update(bytes([P[1]]))
                for q in range(P[12]):
                    uv.append(b[o+off[2]+4*q:o+off[2]+4*q+4].hex())
            except Exception as x:bad+=100
        A=[struct.unpack_from('<HBBBBHHHI',b,s+4*nb+32*np+16*k) for k in range(na)]
        r.append((n,i,m['id'],m['f1'],m['scale'],nb,np,na,bad,hs.hexdigest() if np else '',tuple(sorted(set(uv))),[a[1] for a in A],w[4:8].hex(),dict(ct),len(tex)))
    return r
def indexar(n=4):
    """Le todos os BSX e devolve um resumo de cada modelo."""
    with ProcessPoolExecutor(n) as e:L=[x for r in e.map(job,sorted(glob.glob(O+'*.BSX')),chunksize=16) for x in r]
    er=[x for x in L if x[0]=='err' or x[8]]
    if er:print('modelos com problema:',er[:5])
    return [x for x in L if x[0]!='err']
