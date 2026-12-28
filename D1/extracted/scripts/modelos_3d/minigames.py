"""Minigames: moto (H_KAWAI), snowboard (TMD) e demais pacotes de MINI/."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ff7 import *
import caminhos,struct,glb
import numpy as np
from PIL import Image
from batalha import rgba
M=caminhos.ORIGINAL+'MINI/'
def vram_tims(d,v=None):
    v=np.zeros((512,1024),'<u2') if v is None else v
    for _,b,cl,(x,y,w,h),px,_ in tims(d):
        if cl:p,cw,ch,cx,cy=cl;v[cy:cy+ch,cx:cx+cw]=np.frombuffer(p,'<u2',cw*ch).reshape(ch,cw)
        v[y:y+h,x:x+w]=np.frombuffer(px,'<u2',w*h).reshape(h,w)
    return v
class Tex:
    """textura de um poligono a partir da VRAM: f=(indices,uvs|None,cores|None,clut,tpage,translucido)"""
    def __init__(s,v):s.v=v;s.c={}
    def pagina(s,cl,tp):
        if (cl,tp) not in s.c:
            m=tp>>7&3;px=(tp&15)*64;py=(tp>>4&1)*256;a=s.v[py:py+256,px:px+{0:64,1:128}.get(m,256)].astype('<u2').tobytes();a=np.frombuffer(a,'u1').reshape(256,-1)
            if m>1:im=rgba(a.tobytes()).reshape(256,-1,4)
            else:
                if m==0:a=np.stack([a&15,a>>4],2).reshape(256,-1)
                p=s.v[cl>>6&511,(cl&63)*16:(cl&63)*16+(16 if m==0 else 256)];p=np.concatenate([p,np.zeros(256,'<u2')])[:256];im=a
            if im.ndim==2:                                   # com paleta: a imagem fica bem menor
                z=np.zeros((256,256),'u1');z[:,:im.shape[1]]=im[:,:256];q=rgba(p.astype('<u2').tobytes())
                if im.shape[1]<256:q=np.vstack([q[:255],[[0,0,0,0]]]).astype('u1');z[:,im.shape[1]:]=255
                i=Image.fromarray(z);i=i.convert('L');i.putpalette(q[:16 if m==0 else 256].tobytes(),'RGBA');s.c[cl,tp]=i
            else:z=np.zeros((256,256,4),'u1');z[:,:im.shape[1]]=im[:,:256];s.c[cl,tp]=Image.fromarray(z)
        return s.c[cl,tp]
    def __call__(s,f):
        t=f[5]
        if f[1] is None:return ('cor_translucida' if t else 'cor',None,'BLEND' if t else None,.5 if t else 1.,None)
        tp=f[4]&0x1ff;return (f'textura_{tp:03x}_{f[3]:04x}'+('_translucida' if t else ''),s.pagina(f[3],tp),'BLEND' if t else 'MASK',.5 if t else 1.,[((u+.5)/256,(w+.5)/256) for u,w in f[1]])
def tmd(d,p=0):
    """TMD padrao do PlayStation -> [(V,F)] por objeto"""
    assert u32(d,p)==0x41;fl,n=u32(d,p+4),u32(d,p+8);O=[];b=0 if fl&1 else p+12
    for i in range(n):
        vt,nv,nt,nn,pt,np_,sc=struct.unpack_from('<6Ii',d,p+12+28*i);V=[struct.unpack_from('<3h',d,b+vt+8*k) for k in range(nv)];q=b+pt;F=[]
        for _ in range(np_):
            ol,il,fg,md=d[q:q+4];u=q+4;q=u+4*il
            if md>>5!=1:raise ValueError(('primitiva',hex(md)))
            nk=4 if md&8 else 3;G=md&16;T=md&4;uv=cl=tp=None;C=None
            if T:
                uv=[(d[u+4*k],d[u+4*k+1]) for k in range(nk)];cl=u16(d,u+2);tp=u16(d,u+6);u+=4*nk
            if fg&1:
                m=nk if G else 1;C=[tuple(d[u+4*k:u+4*k+3]) for k in range(m)]*(1 if G else nk);u+=4*m;I=struct.unpack_from(f'<{nk}H',d,u);u+=2*nk
            else:
                if not T:m=nk if fg&4 else 1;C=[tuple(d[u+4*k:u+4*k+3]) for k in range(m)]*(1 if fg&4 else nk);u+=4*m
                if G:I=struct.unpack_from(f'<{2*nk}H',d,u)[1::2];u+=4*nk
                else:I=struct.unpack_from(f'<{nk+1}H',d,u)[1:];u+=2*nk+2
            if (u+3&~3)!=q or max(I)>=nv:raise ValueError(('tamanho',hex(md),fg,il,u,q,I,nv))
            if T and C:C=[tuple(min(255,2*c) for c in x) for x in C]
            F.append((I,uv,C,cl,tp,bool(md&2),(md,fg)))
        O.append((V,F))
    return O
BASE=0x800a0000  # onde os programas dos minigames sao carregados na memoria
def programa(f):
    r=open(M+f,'rb').read();return gz(r,r.find(b'\x1f\x8b'))[0]
# ---- snowboard
PISTAS=[('SNOBO.BIN','TMD.LZS','TIM.LZS',0x2000c,0x337d4,{'pista_grande_geleira':range(7)}),
 ('SNOBO2.BIN','TMD2.LZS','TIM2.LZS',0x185d8,0x2824c,{'pista_a':[0,1],'pista_b':[2,3],'pista_c':[2,4]})]
def percurso(d,o):
    """tipo do piso, objetos, angulo e posicao de cada trecho"""
    h=struct.unpack_from('<8I',d,o);n=h[0]&0xffff;a=lambda k,t,m:np.frombuffer(d,t,n*m,h[k]-BASE).reshape(n,-1)
    return n,a(2,'u1',1)[:,0],a(5,'u1',4),a(6,'<i2',1)[:,0],a(7,'<i4',3)
def piso(d,p):
    """bloco de 884 bytes: grade de 7x7 pontos com cor e 72 triangulos"""
    V=[struct.unpack_from('<3h',d,p+8+8*k) for k in range(49)];C=[tuple(d[p+400+4*k:p+403+4*k]) for k in range(49)]
    return V,[(I:=tuple(d[p+596+4*k:p+599+4*k]),None,[C[i] for i in I],None,None,False) for k in range(72)]
def pista(d,O,pp,tab,quais):
    P=[]
    for g in quais:
        n,ty,ob,an,po=percurso(d,tab+32*g);VV=[];FF=[]
        for i in range(n):
            a=int(an[i])*2*np.pi/4096;c,s=np.cos(a),np.sin(a)
            for V,F in [piso(d,pp+884*int(ty[i]))]+[O[int(o)][:2] for o in ob[i] if o]:
                V=np.array(V,float);k=len(VV);VV+=(np.c_[V[:,0]*c+V[:,2]*s,V[:,1],-V[:,0]*s+V[:,2]*c]+po[i]).tolist();FF+=[(tuple(x+k for x in f[0]),)+tuple(f[1:]) for f in F]
        P.append((f'percurso_{g}',VV,FF))
    return P
# ---- moto na rodovia
def moto():
    """[(dados, modelo)], vram"""
    import mundo
    d=open(M+'H_KAWAI.BIN','rb').read();b,R=mundo.modelos(d,0);v=mundo.K.VR(None,0,99);vram_tims(open(M+'H_TEX.BIN','rb').read(),v.v);return b,R,v
# ---- corrida de chocobos: CHOCOBO.DAT e uma sequencia de blocos LZS em setores fixos (numeros usados pelo programa)
CORRIDA={'pista_curta':(0x33e,0x3c1,0x3f1),'pista_longa':(0x293,0x32c,0x3ce)}      # pista, texturas, modelos
FUNDO=[0x417,0x433,0x459,0x49c]
def bloco(s):
    d=open(M+'CHOCOBO.DAT','rb').read();p=(s-0x293)*2048;return lzs(d[p:p+4+u32(d,p)])
def corrida(nome,fundo=0x417):
    """-> partes da pista [(nome,V,F)], vram, (dados, modelos)"""
    import mundo
    a,t,m=CORRIDA[nome];d=bloco(a);B=0x80110000;h=struct.unpack_from('<18I',d,0);p=lambda k:h[k]-B
    v=mundo.K.VR(None,0,99);v.v[0:256,384:640]=np.frombuffer(bloco(t),'<u2').reshape(256,256);v.v[256:512,320:704]=np.frombuffer(bloco(fundo),'<u2').reshape(256,384)
    rgb=lambda x:(x&255,x>>8&255,x>>16&255);P=[]
    def junta(nm,L):
        V=[];F=[]
        for vs,uv,cs,cl,tp,s in L:F.append((tuple(range(len(V),len(V)+len(vs))),uv,cs,cl,tp,s));V+=vs
        if L:P.append((nm,V,F))
    S=struct.unpack_from
    def quad(q):
        x=S('<16hII',d,q);b=d[q:q+40];w=lambda o:b[o]|b[o+1]<<8
        return [x[0:3],x[4:7],x[8:11],x[12:15]],None,[rgb(x[17]),rgb(w(0x16)|b[0xf]<<16),rgb(w(0x1e)|b[0x23]<<16),rgb(x[16])],0,0,0
    def tri(q):
        x=S('<12hI',d,q);b=d[q:q+28];w=lambda o:b[o]|b[o+1]<<8
        return [x[0:3],x[4:7],x[8:11]],None,[rgb(x[12]),rgb(w(6)|b[0xe]<<16),rgb(w(0x16)|b[0xf]<<16)],0,0,0
    def tri2(q):
        x=S('<12h3I',d,q);return [x[0:3],x[4:7],x[8:11]],None,[rgb(c) for c in x[12:15]],0,0,0
    junta('pista',[quad(p(4)+40*i) for i in range(h[3])]+[tri(p(6)+28*i) for i in range(h[5])]);junta('distante',[tri2(p(10)+36*i) for i in range(h[9]&0x7fff)])
    pl=[]
    for i in range(h[11]):                                # placas sempre viradas para a camera; aqui, duas laminas cruzadas
        x,y,z,cl,tp,w,al,u1,u3,u0,u2=S('<3h2H2h4H',d,p(12)+22*i);uv=[(u&255,u>>8) for u in(u0,u1,u2,u3)];l,a=2*w,4*al
        for dx,dz in((l,0),(0,l)):pl.append(([(x-dx,y,z-dz),(x+dx,y,z+dz),(x-dx,y-a,z-dz),(x+dx,y-a,z+dz)],uv,None,cl,tp,0))
    junta('placas',pl);P=[(n,[(x,-y,-z) for x,y,z in V],F) for n,V,F in P]   # so aqui o eixo vertical cresce para cima
    b,R=mundo.modelos(b'\0'*0+bloco(m),0);return P,v,(b,R),h
# ---- montanha-russa (Speed Square): XBIN2.BIN, secoes de XBINADR.BIN
def montanha():
    """-> (partes da cena, {numero: (V,F)} dos objetos moveis, vram)"""
    r=open(M+'XBIN2.BIN','rb').read();d=lzs(r) if is_lzs(r) else r;S=[x-0x800f0000 for x in struct.unpack('<17I',open(M+'XBINADR.BIN','rb').read()[:68])]
    q=[u32(d,S[1]+20*i) for i in range(100)];n=(S[10]-S[9])//36;n=(0xf94ec-0x6fe40)//36;assert sum(q)==n,(sum(q),n)
    vis=set(np.frombuffer(d,'<u2',(0x6fe40-0x3c87c)//2,0x3c87c).tolist());cena=[];obj={};t=0
    for i,k in enumerate(q):
        V=[];F=[]
        for j in range(t,t+k):
            x=struct.unpack_from('<12h12B',d,0x6fe40+36*j);F.append(((len(V),len(V)+1,len(V)+2),None,[x[12:15],x[16:19],x[20:23]],0,0,0));V+=[x[0:3],x[4:7],x[8:11]]
        if any(j in vis for j in range(t,t+k)):cena.append((f'cenario_{i:02d}',V,F))
        elif k>1:obj[i]=(V,F)
        t+=k
    m=u32(d,S[5]+8);P=np.frombuffer(d,'<i2',8*m,0xa594).reshape(2,m,4)[:,:,:3];V=[];F=[]
    for i in range(0,m-8,8):                              # trilho: faixa de textura entre os dois tracados
        a=[P[0,i],P[1,i],P[0,i+8],P[1,i+8]]
        if max(abs(a[2].astype(int)-a[0]).max(),abs(a[3].astype(int)-a[1]).max())>1500:continue
        k=len(V);V+=[tuple(int(z) for z in p) for p in a];F.append(((k,k+1,k+2,k+3),[(0,0),(31,0),(0,31),(31,31)],None,0x7801,0x2c,0))
    return cena+[('trilho',V,F)],obj,vram_tims(open(M+'TEX.BIN','rb').read())
def rodovia():
    """{numero: (V,F)} das pecas do cenario da fuga de moto (H_XBIN.BIN)"""
    d=open(M+'H_XBIN.BIN','rb').read();O={};t=0;q=[u16(d,0x200c+24*i) for i in range(178)];assert sum(q)==(0x6d1cc-0x3104)//36
    for i,k in enumerate(q):
        V=[];F=[]
        for j in range(t,t+k):
            x=struct.unpack_from('<12h12B',d,0x3104+36*j);F.append(((len(V),len(V)+1,len(V)+2),None,[x[12:15],x[16:19],x[20:23]],0,0,0));V+=[x[0:3],x[4:7],x[8:11]]
        if k>1:O[i]=(V,F)
        t+=k
    return O
# ---- submarino: 4 modelos dentro do proprio programa; Forte Condor: relevo usado pelas tropas (o fundo e uma imagem 2D)
def submarinos():
    d=programa('SUBMAR.BIN');R=[]
    for i in range(4):
        v,f,c,n=struct.unpack_from('<4I',d,0xeaa0+16*i);v-=BASE;f-=BASE;c-=BASE;n-=1
        F=[(tuple(d[f+4*k:f+4*k+3]),None,[tuple(d[c+12*k+4*j:c+12*k+4*j+3]) for j in range(3)],0,0,0) for k in range(n)]
        R.append(([struct.unpack_from('<3h',d,v+8*k) for k in range(max(max(x[0]) for x in F)+1)],F))
    return R
def condor():
    r=open(M+'CONDOR0.LZS','rb').read();d=lzs(r) if is_lzs(r) else r;p=u32(d,8);n=u32(d,p);V=[];F=[]
    for i in range(n):
        x=struct.unpack_from('<12h',d,p+16+32*i);g=x[0:3];m=(sum(a*a for a in g)**.5 or 1);l=int(110+100*max(0,(-g[1]*.8+g[0]*.4-g[2]*.4)/m));k=len(V)
        F.append(((k,k+1,k+2),None,[(l,l,l)]*3,0,0,0));V+=[x[3:6],x[6:9],x[9:12]]   # sem cor no jogo; o cinza vem da inclinacao
    return V,F
