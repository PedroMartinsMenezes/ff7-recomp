"""Cenarios pre-renderizados: imagem completa e camadas.  Uso interno: cenarios.py ORIGINAL SAIDA"""
import sys,os,glob,collections; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from ff7 import *; from img import *
from multiprocessing import Pool
O,X=sys.argv[1:3]
def vram(b):
    v=np.zeros((512,1024),'<u2');p=0
    while p+12<=len(b):
        L,x,y,w,h=struct.unpack_from('<IHHHH',b,p)
        if L<12 or L!=12+w*h*2 or p+L>len(b) or x+w>1024 or y+h>512: break
        v[y:y+h,x:x+w]=np.frombuffer(b,'<u2',w*h,p+12).reshape(h,w);p+=L
    return v
def layers(T):
    h=struct.unpack_from('<4I',T); A=struct.unpack_from(f'<{(h[0]-16)//2}H',T,16);L=[];cur=[];grp=[];i=0
    while i<len(A):
        if A[i]==0x7fff: L.append(cur+[(r,None) for r in grp]);cur=[];grp=[];i+=1;continue
        if i+2>=len(A): break
        if A[i]==0x7ffe: cur+=[(r,A[i+1]) for r in grp];grp=[]
        else: grp.append(A[i:i+3])
        i+=3
    return h,L
def render(f):
  n=os.path.basename(f)[:-4]
  try:
    b=lzs(open(f,'rb').read());o=u32(b)-28;q=u32(b,8)-o;e=u32(b,12)-o;T=b[q:e]
    if len(T)<16 or u32(T)<16 or u32(T)>len(T): return n,'vazio',0
    h,L=layers(T);v=vram(lzs(open(f[:-3]+'MIM','rb').read()));C=struct.unpack_from(f'<{(h[2]-h[1])//2}H',T,h[1]);cache={};tiles=[]
    n1=sum(r[2] for r,_ in L[0]);n2=sum(r[2] for r,_ in L[1]);n3=sum(r[2] for r,_ in L[2])
    base=[(h[0],0,8,16),(h[2],n1,14,16),(h[3],n1+n2,10,32),(h[3],n1+n2,10,32)]
    bad=0
    for li,l in enumerate(L[:4]):
        off,first,sz,ts=base[li]
        for (y0,s,c),t in l:
            for k in range(s,s+c):
                p=off+(k-first)*sz;x,y,u,w,cl=struct.unpack_from('<hhBBH',T,p);par=st=0;z=4095 if li==0 else 4096 if li==2 else 0
                if li==1: tp,z,par,st=struct.unpack_from('<HHBB',T,p+8);z&=0xfff
                else:
                    if t is None or t>=len(C): bad+=1;continue
                    tp=C[t]
                    if li>1: par,st=T[p+8],T[p+9]
                bl=(tp>>5&3) if par&128 else None;par&=127;bpp=tp>>7&3
                key=(tp&0x19f,u,w,cl if bpp<2 else 0,ts)
                if key not in cache:
                    px=(tp&15)*64;py=(tp>>4&1)*256;d=[4,2,1,1][bpp];xs=px+u//d
                    a=idx(v[py+w:py+w+ts,xs:xs+ts//d],bpp)
                    if a.shape!=(ts,ts): bad+=1;cache[key]=None
                    else: cache[key]=v[(cl>>6)&511,((cl&63)*16+a)&1023] if bpp<2 else a
                a=cache[key]
                if a is not None: tiles.append((li,z,par,st,bl,x,y,ts,a))
    if not tiles: return n,'sem tiles',bad
    x0=min(t[5] for t in tiles);y0=min(t[6] for t in tiles);W=max(t[5]+t[7] for t in tiles)-x0;Hh=max(t[6]+t[7] for t in tiles)-y0
    def comp(ts,blend):
        c=np.zeros((Hh,W,4),'u1')
        for li,z,par,st,bl,x,y,sz,a in ts:
            r=rgba(a);d=c[y-y0:y-y0+sz,x-x0:x-x0+sz];m=a!=0
            if bl is not None and blend:
                semi=m&(a>>15==1);B=d[...,:3].astype(int);Fg=r[...,:3].astype(int)
                R=[(B+Fg)//2,B+Fg,B-Fg,B+Fg//4][bl].clip(0,255)
                d[semi,:3]=R[semi];d[semi,3]=255;m=m&~semi
            d[m]=r[m]
        return c
    first={}
    for t in tiles:
        if t[2]: first[t[2]]=min(first.get(t[2],255),t[3])
    order=sorted(tiles,key=lambda t:-t[1])
    full=comp([t for t in order if not t[2] or t[3]==first[t[2]]],True);full[full[...,3]==0]=0  # areas vazias em preto
    save(full[...,:3],f'{D}/cenarios/{n}.png');N=1
    G={}
    for t in order: G.setdefault(f'param{t[2]:02d}_estado{t[3]:03d}' if t[2] else f'camada{t[0]+1}',[]).append(t)
    if len(G)>1:
        os.makedirs(f'{D}/cenarios_camadas/{n}',exist_ok=True)
        for g,ts in G.items():
            im=comp(ts,False)
            if g[0]=='p':
                ys,xs=np.where(im[...,3]);
                if not len(ys): continue
                im=im[ys.min():ys.max()+1,xs.min():xs.max()+1]
            save(im,f'{D}/cenarios_camadas/{n}/{g}.png');N+=1
    return n,'ok',bad,N,(W,Hh)
  except Exception as ex: return n,'ERRO '+repr(ex),0
D=X+'/imagens'
if __name__=='__main__':
    F=sorted(glob.glob(O+'/FIELD/*.DAT'))
    os.makedirs(D+'/cenarios',exist_ok=True);os.makedirs(D+'/cenarios_camadas',exist_ok=True)
    with Pool(2) as p: R=p.map(render,F,8)
    print(collections.Counter(r[1] for r in R),'arquivos',sum(r[3] for r in R if len(r)>3),'tiles ruins',[(r[0],r[2]) for r in R if r[2]]);print([r for r in R if r[1] not in('ok','vazio')][:10])
