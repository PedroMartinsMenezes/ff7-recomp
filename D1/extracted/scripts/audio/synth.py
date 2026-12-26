"""Sintetizador que imita o chip de som do PlayStation.  Uso interno: synth.py ORIGINAL SAIDA song|sfx [selecao] [processos]"""
import sys,os,subprocess,wave,time; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import caminhos
from snd import *
FFM=caminhos.ffmpeg()
from multiprocessing import Pool
MODE=sys.argv[3];SEL=sys.argv[4] if len(sys.argv)>4 else '';SR=44100
B1=bank('INSTR');B2=dict(B1);B2.update({k+53:v for k,v in bank('INSTR2').items()})
for q in list(B1.values())+list(B2.values()): q['f']=q['s'].astype('f4')/32768
EC={}
def envcurve(ph):
    """(attack..sustain) breakpoints for params"""
    if ph in EC: return EC[ph]
    ar,am,dr,sl,sr,sm=ph;T=[0.];L=[0.];t=0;l=0
    def seg(rate,ex,dec,stop):
        nonlocal t,l
        if rate>=127 and not(stop==32767): T.append(1e6);L.append(l);return
        sh,st=rate>>2,rate&3;cy=1<<max(0,sh-11);s=(-8+st if dec else 7-st)<<max(0,11-sh);k=0
        while (l>stop if dec else l<stop) and t<SR*60:
            d=min(-1,s*l>>15) if ex and dec else s
            m=max(1,int(abs((l*.004+1)/d))) if dec else max(1,int(200/d));t+=cy*m*(4 if ex and not dec and l>0x6000 else 1);l=max(0,min(32767,l+d*m));T.append(t);L.append(l)
    seg(ar,am==5,False,32767);seg(dr*4,True,True,min(32767,(sl+1)*2048));dn=bool(sm&2);seg(sr,sm>=5,dn,0 if dn else 32766);T.append(1e7);L.append(l)
    EC[ph]=(np.array(T)/SR,np.array(L)/32768);return EC[ph]
def relcurve(rr,rm,n):
    if rr>=31 and False: return
    k=(rr,rm)
    if k not in EC:
        t=0;l=32767;T=[0];L=[l];rate=rr*4;sh=rate>>2;cy=1<<max(0,sh-11);s=-8<<max(0,11-sh)
        while l>8 and t<SR*8:
            d=min(-1,s*l>>15) if rm==7 else s;m=max(1,int((l*.01+1)/-d));t+=cy*m;l=max(0,l+d*m);T.append(t);L.append(l)
        EC[k]=(np.array(T+[t+1])/SR,np.array(L+[0])/32768)
    return EC[k]
RT=open(O+'/SCUS_941.63','rb').read()[0x3b3f0:0x3b3f0+680];RI={}
def reverb_ir(m):
    if m in RI: return RI[m]
    R=struct.unpack_from('<32h',RT,(m-1)*68+4);U=[(x&0xffff)*4 for x in R];g=[x/32768 for x in R];N=22050*4;out=np.zeros((2,2,N),'f4');Z=0x20000
    for ch in(0,1):
        b=[0.]*Z;acc=[0.]*N,[0.]*N
        for n in range(N):
            i=(g[30],g[31])[ch] if n==0 else 0.;I=(i if ch==0 else 0.,i if ch==1 else 0.)
            for a,d,c in((10,16,0),(11,17,1),(18,25,0),(19,24,1)):
                p=b[(n+U[a]-1)%Z];b[(n+U[a])%Z]=(I[c]+b[(n+U[d])%Z]*g[7]-p)*g[2]+p
            for c in(0,1):
                s=g[3]*b[(n+U[12+c])%Z]+g[4]*b[(n+U[14+c])%Z]+g[5]*b[(n+U[20+c])%Z]+g[6]*b[(n+U[22+c])%Z]
                a=n+U[26+c];q=b[(a-U[0])%Z];s-=g[8]*q;b[a%Z]=s;s=s*g[8]+q
                a=n+U[28+c];q=b[(a-U[1])%Z];s-=g[9]*q;b[a%Z]=s;s=s*g[9]+q
                acc[c][n]=s
        out[ch,0]=acc[0];out[ch,1]=acc[1]
    RI[m]=out;return out
def up(x):
    n=x.shape[-1];X=np.fft.rfft(x);Y=np.zeros(n+1,complex);Y[:len(X)]=X;return np.fft.irfft(Y*2,2*n)
def tmap(chs,t0,upto):
    ev=sorted([e for c in chs for e in c.ev if e[1] in('tempo','tslide')],key=lambda e:e[0]);T=np.full(upto+1,float(t0));cur=float(t0);p=0
    for j,e in enumerate(ev):
        if e[0]>upto: break
        nx=min(upto+1,ev[j+1][0] if j+1<len(ev) else upto+1)
        if e[1]=='tempo': cur=e[2];T[e[0]:]=cur
        else:
            n=e[2];k=np.arange(max(0,nx-e[0]));v=cur+(e[3]-cur)*np.minimum(k+1,n)/n;T[e[0]:nx]=v;cur=v[-1] if len(v) else cur;T[nx:]=cur
    return np.concatenate([[0],np.cumsum(65536/np.maximum(T,1)*K)])
VL={**{k:('sq',2) for k in range(6)},6:('sin',40),7:('sin',40),10:('sin',40),11:('sin',20),8:('sin',20),14:('sin',20),9:('tri',16),12:('tri',16),13:('tri',16),15:('tri',16)}
def render(chs,bank_,endsec,tm,rmode,seed=1):
    N=int(endsec*SR)+1;mix=np.zeros((2,N),'f4');wet=np.zeros((2,N),'f4');rng=np.random.default_rng(seed);revd=0;nt=len(tm)-1
    for c in chs:
        cur=dict(prog=None,ovl=None,bal=64,noise=0,nclk=16,vib=None,rev=0);ad={};cc={7:0,10:64,1:0};notes=[];P=np.zeros(nt+1,'f4');V=np.zeros(nt+1,'f4');Pn=np.full(nt+1,64.,'f4');lt={'b':0,7:0,10:0};vals={'b':0.,7:0.,10:64.};open_=None
        def upd(k,t,v):
            a={'b':P,7:V,10:Pn}[k];a[lt[k]:t]=vals[k];lt[k]=t;vals[k]=v
        for e in c.ev:
            t,k=e[0],e[1]
            if t>=nt: break
            if k=='bend': upd('b',t,(e[2]-8192)*24/8192)
            elif k=='cc':
                if e[2]==7: upd(7,t,(e[3]/127)**2)
                elif e[2]==10: upd(10,t,float(e[3]))
                elif e[2]==91: cur['rev']=e[3]>0
                elif e[2]==1: cc[1]=e[3]
            elif k=='prog': cur['prog']=e[2];ad={}
            elif k=='adsr':
                o,a=e[2],e[3]
                if o==0xB3: ad={}
                elif o==0xB0: ad['dr']=a[0];ad['sl']=a[1]
                else: ad[{0xAD:'ar',0xAE:'dr',0xAF:'sl',0xB1:'sr',0xB2:'rr',0xB7:'am',0xBB:'sm',0xBF:'rm'}[o]]=a[0]
            elif k in cur: cur[k]=e[2] if k!='vib' else e[2:]
            elif k=='revd': revd=max(revd,(e[2]-65536 if e[2]>32767 else e[2])/32768,key=abs)
            elif k=='on': open_=[t,None,e[2],dict(cur),dict(ad),cc[1]];notes.append(open_)
            elif k=='off' and open_: open_[1]=t;open_=None
        for k in('b',7,10): upd(k,nt+1,vals[k])
        for j,(t0,t1,key,cu,ad_,vd) in enumerate(notes):
            s0=int(tm[t0]*SR)
            if s0>=N: break
            t1=nt if t1 is None else t1;s1=int(tm[t1]*SR);nxt=int(tm[notes[j+1][0]]*SR) if j+1<len(notes) else N
            for vi,ins in enumerate((cu['prog'],cu['ovl'])):
                q=bank_.get(ins)
                if ins is None or q is None: continue
                p={**{k:q[k] for k in('ar','am','dr','sl','sr','sm','rr','rm')},**ad_};rt,rl=relcurve(p['rr']&31,p['rm'],0);stop=min(N,nxt,s1+int(rt[-1]*SR)+1);n=stop-s0
                if n<=0: continue
                tk=np.arange(t0,min(nt,int(np.searchsorted(tm,stop/SR))+1)+1);kt=tm[tk]-tm[t0];x=np.arange(n)/SR;ix=np.minimum(np.searchsorted(kt,x,side='right')-1,len(tk)-1);sem=P[tk].astype('f8')
                pit=2.**((key-bank_[cu['prog']]['root']+sem)/12)
                if cu['vib'] and vd:
                    dl,rate,ty=cu['vib'];w,L=VL.get(ty,('tri',16));k_=np.maximum(0,tk-t0-dl)//rate/L;wv={'sin':np.sin(2*np.pi*k_),'tri':2/np.pi*np.arcsin(np.sin(2*np.pi*k_)),'sq':np.where(k_%1<.5,1,-1)}[w]*((tk-t0)>=dl);pit=pit*(1+wv*(vd/128)*(15/256))
                st=np.minimum(pit,4.)[ix];f=q['f'];ln=len(f);lp=q['loop']
                if cu['noise']:
                    nc=cu['nclk']&63;fr=SR*((nc&3)+4)/(0x20000>>(nc>>2));zz=np.arange(n)*fr/SR;y=rng.uniform(-1,1,int(zz[-1])+2).astype('f4')[zz.astype(int)]
                else:
                    ph=np.cumsum(st)-st[0];i0=ph.astype(np.int64);fr=(ph-i0).astype('f4');y=0.;ws=[np.exp(-(fr+1-o)**2/.644) for o in range(4)];sw=ws[0]+ws[1]+ws[2]+ws[3]
                    for o in range(4):
                        a=i0+o
                        if lp is not None: a=np.where(a>=ln,lp+(a-lp)%(ln-lp),a);y=y+f[a]*ws[o]
                        else: y=y+np.where(a<ln,f[np.minimum(a,ln-1)],0)*ws[o]
                    y=y/sw
                et,el=envcurve((p['ar'],p['am'],p['dr'],p['sl'],p['sr'],p['sm']));env=np.interp(x,et,el);r=s1-s0
                if r<n: env[max(0,r):]=(env[max(0,r-1)] if r>0 else env[0])*np.interp(np.arange(n-max(0,r))/SR,rt,rl)*1.0
                g=V[tk][ix];pn=Pn[tk][ix]/127
                if cu['ovl'] is not None: g=g*((127-cu['bal'])/128 if vi==0 else cu['bal']/128)
                y=y*env*g;L_=y*(1-pn);R_=y*pn;mix[0,s0:stop]+=L_;mix[1,s0:stop]+=R_
                if cu['rev']: wet[0,s0:stop]+=L_;wet[1,s0:stop]+=R_
    if 1<=rmode<=9 and revd and wet.any():
        ir=reverb_ir(rmode);LI=ir.shape[-1];M=1<<19;BL=M-LI;I=np.fft.rfft(ir,M);h=np.hanning(9);h/=h.sum()
        d=np.stack([np.convolve(wet[k][:N//2*2],h,'same')[::2] for k in(0,1)]).astype('f4');z=np.zeros((2,N//2+M+1),'f4')
        for p in range(0,d.shape[1],BL):
            F=np.fft.rfft(d[:,p:p+BL],M)
            for k in(0,1): z[k,p:p+M]+=np.fft.irfft(F[0]*I[0,k]+F[1]*I[1,k],M)
        for k in(0,1): mix[k]+=(np.interp(np.arange(N)/2,np.arange(z.shape[1]),z[k])*revd).astype('f4')
    return mix
def write(path,mix,flac,tags=()):
    pk=float(np.abs(mix).max());g=min(1.,.98/pk) if pk else 1;d=(mix*g*32767).round().astype('<i2').T.tobytes()
    if not flac:
        w=wave.open(path,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(d);w.close()
    else:
        r=subprocess.run([FFM,'-loglevel','error','-y','-f','s16le','-ar','44100','-ac','2','-i','-','-c:a','flac','-f','flac',*sum((['-metadata',t] for t in tags),[]),path+'.part'],input=d,capture_output=True)
        assert not r.returncode,r.stderr
        os.replace(path+'.part',path)
    return pk
def dosong(a):
    fn,ti,s,nm,i=a
    try:
        t=time.time();chs,end,lp=song(s);nt=min(60000,end+(3000 if lp else 0));tm=tmap(chs,0xffff,nt);es=tm[min(end,nt)]
        if es<20 and lp and lp[1]>lp[0]:
            k=2
            while es<20 and end<50000 and k<60: end+=lp[1]-lp[0];k+=1;tm=tmap(chs,0xffff,min(60000,end+3000));es=tm[min(end,len(tm)-1)]
        tail=8 if lp else 4;tot=min(es+tail,tm[-1]+(0 if lp else tail))
        m=render(chs,B2 if nm=='lb2' else B1,tot,tm,u16(s,8))
        if not np.abs(m).any(): return fn+' silencio'
        if lp: n=int(tail*SR);n=min(n,m.shape[1]);m[:,-n:]*=np.linspace(1,0,n,dtype='f4')
        pk=write(f'{A}/musica/{fn}.flac',m,True,(f'title={ti or nm}','album=Final Fantasy VII (PSX)',f'track={i}'));return f'{fn} {m.shape[1]/SR:.1f}s pico={pk:.2f} rev={u16(s,8)} t={time.time()-t:.0f}'
    except Exception as x: import traceback;return fn+' ERRO '+traceback.format_exc()[-300:]
D_=open(O+'/SOUND/EFFECT.ALL','rb').read()
def sfxch(i,cap=1100):
    o=[u16(D_,i*4),u16(D_,i*4+2)]
    if o==[0xffff]*2 or (o==[0,0] and i>0): return None
    return [Ch(D_,0x1000+x,cap,True).run() for x in o if x!=0xffff and 0x1000+x<len(D_)]
def dosfx(i):
    try:
        c=sfxch(i)
        if not c: return 'x'
        if not any(e[1]=='on' for q in c for e in q.ev): return 'mudo'
        end=max(q.end for q in c);loop=end>=1100;midi(f'{A}/efeitos_midi/efeito_{i:03d}.mid',c,min(end,1100),b'SFX %d'%i,0,None,0x66a8)
        tm=tmap(c,0x66a8,min(end,1100)+1);tot=min(tm[-1]+(0 if loop else 3),10);m=render(c,B1,tot,tm,0,i)
        nz=np.flatnonzero(np.abs(m).max(0)>1e-4)
        if not len(nz): return 'silencio'
        if loop: n=2*SR;m[:,-n:]*=np.linspace(1,0,n,dtype='f4')
        else: m=m[:,:nz[-1]+200]
        pk=write(f'{A}/efeitos/efeito_{i:03d}.wav',m,False);return 'ok-loop' if loop else 'ok'
    except Exception as x: import traceback;return f'ERRO {i} '+traceback.format_exc()[-300:]
if __name__=='__main__':
    for d in('musica','efeitos','efeitos_midi','musica_midi'): os.makedirs(f'{A}/{d}',exist_ok=True)
    if MODE=='sfx':
        a,b=map(int,(SEL or '0:1024').split(':'))
        with Pool(int(sys.argv[5]) if len(sys.argv)>5 else 1) as p: R=p.map(dosfx,range(a,b),8)
        C=collections.Counter(r.split()[0] for r in R);print(C);[print(r) for r in R if r[:4]=='ERRO'][:3]
    else:
        names,got=collect();J=[]
        for i in sorted(got):
            for k,s in enumerate(got[i]):
                nm,ti=names.get(i,('x',''));fn=f'{i:02d}_{nm}'+(f'_v{k+1}' if len(got[i])>1 else '')
                if i==1 or (SEL and str(i) not in SEL.split(',')): continue
                if not SEL and os.path.exists(f'{A}/musica/{fn}.flac'): continue
                J.append((fn,ti,s,nm,i))
        J.sort(key=lambda a:-len(a[2]))
        with Pool(3) as p:
            for r in p.imap_unordered(dosong,J): print(r,flush=True)
        print('FIM',len(J))
