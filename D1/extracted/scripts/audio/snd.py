"""Leitura de instrumentos e partituras; grava amostras, SoundFont e MIDI.  Uso interno: snd.py ORIGINAL SAIDA"""
import sys,os,glob,re,json,struct,math,wave,collections; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from ff7 import *
import numpy as np
O,X=sys.argv[1:3];A=X+'/audio'
# ---------- samples ----------
def adpcm(ram,p):
    f0=(0,60,115,98,122);f1=(0,0,-52,-55,-60);h1=h2=0;o=[];q=p;fl=0
    while q+16<=len(ram):
        sh=ram[q]&15;f=min(ram[q]>>4,4);fl=ram[q+1]
        if sh>12: sh=9
        for i in range(28):
            n=ram[q+2+i//2]>>(4*(i&1))&15;n=(n-16 if n>7 else n)<<12>>sh
            s=max(-32768,min(32767,n+((h1*f0[f]+h2*f1[f]+32)>>6)));h2,h1=h1,s;o.append(s)
        q+=16
        if fl&1: break
    return np.array(o,'<i2'),q,bool(fl&2)
def envt(rate,exp,dec,a,b):
    """seconds for the SPU envelope to go a->b (level 0..32767)"""
    if rate>=127 and dec: return 1e9
    sh,st=rate>>2,rate&3;cy=1<<max(0,sh-11);s=(-8+st if dec else 7-st)<<max(0,11-sh);t=0;l=a
    while (l>b if dec else l<b) and t<44100*120:
        d=s
        if exp and dec: d=min(-1,s*l>>15)
        t+=cy*(4 if exp and not dec and l>0x6000 else 1);l+=d
    return t/44100
def bank(n):
    raw=open(f'{O}/SOUND/{n}.ALL','rb').read();d=open(f'{O}/SOUND/{n}.DAT','rb').read();base=u32(raw);ram=bytes(base)+raw[16:16+u32(raw,4)];r={}
    for i in range(128):
        ad,lo,ar,dr,sl,sr,rr,am,sm,rm,*pt=struct.unpack_from('<II8B12I',d,64*i)
        if not ad or not pt[0]: continue
        s,e,rep=adpcm(ram,ad)
        if not len(s): continue
        ls=(lo-ad)//16*28 if rep and ad<=lo<e else None
        r[i]=dict(s=s,loop=ls,root=72-12*math.log2(pt[0]/4096),ar=ar,dr=dr,sl=sl,sr=sr,rr=rr,am=am,sm=sm,rm=rm)
    return r
def wav(path,q):
    s=q['s'].tobytes();rt=q['root'];n=int(math.floor(rt));fr=int((rt-n)*2**32)&0xffffffff;c=struct.pack('<4sI4s4sIHHIIHH',b'RIFF',0,b'WAVE',b'fmt ',16,1,1,44100,88200,2,16)+struct.pack('<4sI',b'data',len(s))+s
    lp=q['loop'];c+=struct.pack('<4sI9I',b'smpl',36+(24 if lp is not None else 0),0,0,22675,max(0,min(127,n)),fr,0,0,int(lp is not None),0)
    if lp is not None: c+=struct.pack('<6I',0,0,lp,len(q['s'])-1,0,0)
    open(path,'wb').write(c[:4]+struct.pack('<I',len(c)-8)+c[8:])
def sf2(path,banks):
    ck=lambda i,d:i+struct.pack('<I',len(d))+d+(b'\0' if len(d)&1 else b'')
    li=lambda t,*c:ck(b'LIST',t+b''.join(c));sm=bytearray();sh=b'';ph=[];pb=[];pg=[];ih=[];ib=[];ig=[];tc=lambda t:int(max(-12000,min(8000,1200*math.log2(max(t,.0009)))));cache={}
    G=lambda o,v:struct.pack('<Hh',o,v)
    k=0
    for bk,(nm,r) in enumerate(banks):
        for i,q in sorted(r.items()):
            s=q['s'];lp=q['loop']
            if lp is not None:
                body=s[lp:]
                while len(s)-lp<112: s=np.concatenate([s,body])
            st=len(sm)//2;sm+=s.tobytes()+(s[lp:lp+48].tobytes() if lp is not None else b'')+bytes(96);rk=int(round(q['root']));nn=f'{nm}_{i:03d}'.encode()
            tune=int(round((rk-q['root'])*100));rk2=max(0,min(127,rk));sh+=struct.pack('<20sIIIIIBbHH',nn,st,st+len(s),st+(lp or 0),st+len(s),44100,rk2,tune,0,1)
            at=envt(q['ar'],q['am']==5,0,0,32767);S=min(32767,(q['sl']+1)*2048);t1=envt(q['dr']*4,1,1,32767,S);dn=q['sm']&2
            t2=envt(q['sr'],q['sm']>=5,1,S,33) if dn else 1e9
            if t2<100: de,su=(t1+t2)*100/60,1000
            else: de=t1*5/max(.1,-20*math.log10(S/32767+1e-9)/20) if S<32000 else .001;su=int(max(0,-200*math.log10(S/32767)))
            re_=envt(q['rr']*4,q['rm']==7,1,32767,33 if q['rm']==7 else 0)*(100/60 if q['rm']==7 else 1)
            gens=G(34,tc(at))+G(36,tc(de))+G(37,su)+G(38,tc(re_))+(G(54,1) if lp is not None else b'')+G(53,k)
            ih.append((nn,len(ib)));ib.append(len(ig)//4 if False else sum(len(x)//4 for x in ig));ig.append(gens);ph.append((nn,i,bk,len(pb)));pb.append(len(pg));pg.append(G(41,k));k+=1
    ngi=sum(len(x)//4 for x in ig)
    PH=b''.join(struct.pack('<20sHHHIII',n,p,b,z,0,0,0) for n,p,b,z in ph)+struct.pack('<20sHHHIII',b'EOP',0,0,len(pb),0,0,0)
    PB=b''.join(struct.pack('<HH',x,0) for x in pb+[len(pg)]);IH=b''.join(struct.pack('<20sH',n,z) for n,z in ih)+struct.pack('<20sH',b'EOI',len(ib));IB=b''.join(struct.pack('<HH',x,0) for x in ib+[ngi])
    d=b'sfbk'+li(b'INFO',ck(b'ifil',struct.pack('<HH',2,1)),ck(b'isng',b'EMU8000\0'),ck(b'INAM',b'FF7 PSX\0'))+li(b'sdta',ck(b'smpl',bytes(sm)))+li(b'pdta',ck(b'phdr',PH),ck(b'pbag',PB),ck(b'pmod',bytes(10)),ck(b'pgen',b''.join(pg)+bytes(4)),ck(b'inst',IH),ck(b'ibag',IB),ck(b'imod',bytes(10)),ck(b'igen',b''.join(ig)+bytes(4)),ck(b'shdr',sh+struct.pack('<20sIIIIIBbHH',b'EOS',0,0,0,0,0,0,0,0,0)))
    open(path,'wb').write(ck(b'RIFF',d))
# ---------- AKAO sequence -> MIDI ----------
LEN=(192,96,48,24,12,6,3,32,16,8,4);SZ={0xA0:1}
for k,v in dict(A1=2,A2=2,A3=2,A4=3,A5=2,A6=1,A7=1,A8=2,A9=3,AA=2,AB=3,AC=2,AD=2,AE=2,AF=2,B0=3,B1=2,B2=2,B3=1,B4=4,B5=2,B6=1,B7=2,B8=4,B9=2,BA=1,BB=2,BC=3,BD=2,BE=1,BF=2,C0=2,C1=2,C2=1,C3=1,C4=1,C5=1,C6=1,C7=1,C8=1,C9=2,CA=1,CB=1,CC=1,CD=1,CE=2,CF=2,D0=1,D1=1,D2=2,D3=2,D4=1,D5=1,D6=1,D7=1,D8=2,D9=2,DA=2,DB=1,DC=2,DD=3,DE=3,DF=3,E8=3,E9=4,EA=3,EB=4,EC=3,ED=1,EE=3,EF=4,F0=4,F1=4,F2=2,F3=1,F4=3,F5=1,F6=2,F7=3,F8=2,F9=1,FD=3,FE=3).items(): SZ[int(k,16)]=v
s8=lambda x:x-256 if x>127 else x
class Ch:
    """interprets one channel; emits (tick,kind,args)"""
    def __init__(c,b,p,cap,sfx):
        c.b=b;c.p=p;c.cap=cap;c.ev=[];c.t=0;c.oct=2 if sfx else 0;c.vol=50. if sfx else 127*.5;c.mas=120 if sfx else 127;c.pan=64.;c.tr=0;c.fine=0;c.ins=5 if sfx else 20;c.drum=None;c.leg=0;c.full=0;c.fix=0;c.one=0;c.porta=0;c.lp=[[0,0]for _ in range(4)];c.li=0;c.jumps=collections.defaultdict(list);c.key=None;c.held=None;c.bend=0.;c.sl={};c.pend=0;c.rev=0;c.noise=0;c.ovl=None;c.lastkey=None;c.err=None;c.cc={}
        c.ctl();c.e('prog',c.ins)
    def e(c,k,*a): c.ev.append((c.t,k)+a)
    def cc_(c,n,v):
        v=max(0,min(127,int(round(v))))
        if c.cc.get(n)!=v: c.cc[n]=v;c.e('cc',n,v)
    def ctl(c): c.cc_(7,127*math.sqrt(max(0,c.vol*c.mas)/16129));c.cc_(10,c.pan)
    def setbend(c,v):
        w=max(0,min(16383,int(round(8192+(v+c.finesemi())*8192/24))))
        if c.cc.get('b')!=w: c.cc['b']=w;c.e('bend',w)
    def finesemi(c): return 12*math.log2(1+c.fine/128) if c.fine>0 else 12*math.log2(1+max(c.fine,-250)/256) if c.fine<0 else 0
    def off(c):
        if c.held is not None: c.e('off',c.held);c.held=None
    def peek(c):
        """class of next note opcode, following jumps: 'tie'/'note'/'rest'"""
        p=c.p;li=c.li;b=c.b
        for _ in range(400):
            if p>=len(b): return 'rest'
            o=b[p]
            if o<0x9a: return 'rest' if o>=0x8f else 'tie' if o>=0x84 else 'note'
            if o==0xc9:
                if (b[p+1] or 256)==c.lp[li][1]+1: p+=2;li=(li-1)&3
                else: p=c.lp[li][0]
            elif o==0xca: p=c.lp[li][0]
            elif o in(0xf0,0xf1):
                if (b[p+1] or 256)==c.lp[li][1]+1:
                    p+=4+struct.unpack_from('<h',b,p+2)[0]
                    if o==0xf1: li=(li-1)&3
                else: p+=4
            elif o==0xee: p+=3+struct.unpack_from('<h',b,p+1)[0]
            elif o in SZ and o!=0xa0: p+=SZ[o]
            else: return 'rest'
        return 'rest'
    def adv(c,n):
        for _ in range(n):
            for k in list(c.sl):
                s=c.sl[k];s[0]-=1
                if k=='bend': c.bend+=s[1]
                elif k=='vol': c.vol+=s[1]
                elif k=='pan': c.pan+=s[1]
                if s[0]<=0: del c.sl[k]
            if c.sl or c.pend: c.ctl();c.setbend(c.bend);c.pend=bool(c.sl)
            c.t+=1
    def run(c):
        b=c.b;guard=0
        while c.t<c.cap:
            if c.p>=len(b): c.err='fim dos dados';break
            guard+=1
            if guard>400000: c.err='guard';break
            p=c.p;o=b[p]
            if o<0x9a:
                c.p+=1;kind='rest' if o>=0x8f else 'tie' if o>=0x84 else 'note';d=c.fix or c.one or LEN[o%11];c.one=0;c.last=d;nx=c.peek();gate=d
                if nx!='tie' and not c.leg and not c.full: gate=max(1,d-2)
                if nx=='rest': c.leg=c.full=0
                if kind=='rest': c.off();c.porta=0;c.lastkey=None;c.adv(d);c.was=0;continue
                if kind=='note':
                    rel=o//11
                    if c.drum is not None:
                        q=c.drum+5*(rel%12);i,k,v,pn=b[q],b[q+1],u16(b,q+2),b[q+4];c.off()
                        if i!=c.ins: c.ins=i;c.e('prog',i)
                        c.vol=v/256;c.pan=pn;c.sl.pop('vol',0);c.sl.pop('pan',0);c.ctl();c.bend=0;c.setbend(0);c.held=min(127,k);c.e('on',c.held)
                    else:
                        k=c.oct*12+rel+c.tr;prev=c.lastkey
                        if getattr(c,'was',0) and c.held is not None and abs(k-c.held)<=24: # legato: retune only
                            c.sl.pop('bend',0);t=k-c.held
                            if c.porta: c.sl['bend']=[c.porta,(t-c.bend)/c.porta]
                            else: c.bend=t
                            c.setbend(c.bend)
                        else:
                            c.off();c.bend=0;c.sl.pop('bend',0)
                            if c.porta and prev is not None and prev!=k and abs(prev-k)<=24: c.bend=prev-k;c.sl['bend']=[c.porta,(k-prev)/c.porta]
                            c.setbend(c.bend);c.held=max(0,min(127,k));c.e('on',c.held)
                        c.lastkey=k
                    if c.pbs: c.sl['bend']=[c.pbs[0],c.pbs[1]/c.pbs[0]];c.lastkey=(c.lastkey or 0)+c.pbs[1];c.pbs=None
                elif c.pbs: c.sl['bend']=[c.pbs[0],c.pbs[1]/c.pbs[0]];c.lastkey=(c.lastkey or 0)+c.pbs[1];c.pbs=None
                c.pend=1;c.was=c.leg;c.adv(gate)
                if gate<d: c.off();c.adv(d-gate)
                elif nx!='tie' and not c.leg: c.off()
                continue
            if o not in SZ or o==0xa0: break
            n=SZ[o];a=b[p+1:p+n];c.p=p+n
            if o in(0xA1,0xF2): c.ins=a[0];c.e('prog',a[0])
            elif o==0xA2: c.one=c.last=a[0];c.fix=0
            elif o==0xA3: c.mas=a[0];c.ctl()
            elif o==0xA4: c.pbs=(a[0] or 256,s8(a[1]))
            elif o==0xA5: c.oct=a[0]
            elif o==0xA6: c.oct=(c.oct+1)&15
            elif o==0xA7: c.oct=(c.oct-1)&15
            elif o==0xA8: c.vol=a[0];c.sl.pop('vol',0);c.ctl()
            elif o==0xA9: n=a[0] or 256;c.sl['vol']=[n,(a[1]-c.vol)/n]
            elif o==0xAA: c.pan=a[0];c.sl.pop('pan',0);c.ctl()
            elif o==0xAB: n=a[0] or 256;c.sl['pan']=[n,(a[1]-c.pan)/n]
            elif o==0xB5: c.cc_(1,(a[0]&127) if a[0]<128 else 127)
            elif o==0xDD: c.cc_(1,(a[1]&127) if a[1]<128 else 127)
            elif o==0xB6: c.cc_(1,0)
            elif 0xAD<=o<=0xB3 or o in(0xB7,0xBB,0xBF): c.e('adsr',o,bytes(a))
            elif o==0xAC: c.e('nclk',a[0])
            elif o==0xB4: c.e('vib',a[0],a[1] or 256,a[2])
            elif o in(0xC4,0xCE): c.e('noise',1)
            elif o in(0xC5,): c.e('noise',0)
            elif o==0xF4: c.ins=a[0];c.e('prog',a[0]);c.e('ovl',a[1])
            elif o==0xF5: c.e('ovl',None)
            elif o==0xF6: c.e('bal',a[0])
            elif o==0xEA: c.e('revd',u16(a))
            elif o==0xEB: c.e('revd',a[1]|a[2]<<8)
            elif o==0xC0: c.tr=s8(a[0])
            elif o==0xC1: c.tr+=s8(a[0])
            elif o==0xC2: c.cc_(91,60)
            elif o in(0xC3,0xCB):
                c.cc_(91,0)
                if o==0xCB: c.e('noise',0);c.e('ovl',None)
            elif o==0xC8: c.li=(c.li+1)&3;c.lp[c.li]=[c.p,0]
            elif o==0xC9:
                L=c.lp[c.li];L[1]+=1
                if L[1]!=(a[0] or 256): c.p=L[0]
                else: c.li=(c.li-1)&3
            elif o==0xCA: L=c.lp[c.li];L[1]+=1;c.p=L[0];c.jumps[p].append(c.t)
            elif o in(0xF0,0xF1):
                if c.lp[c.li][1]+1==(a[0] or 256):
                    c.p+=struct.unpack_from('<h',b,p+2)[0]
                    if o==0xF1: c.li=(c.li-1)&3
            elif o==0xEE:
                c.p+=struct.unpack_from('<h',b,p+1)[0]
                if c.p<=p: c.jumps[p].append(c.t)
            elif o==0xCC: c.leg=1
            elif o==0xCD: c.leg=0
            elif o==0xD0: c.full=1
            elif o==0xD1: c.full=0
            elif o==0xD8: c.fine=s8(a[0])
            elif o==0xD9: c.fine+=s8(a[0])
            elif o==0xDA: c.porta=a[0] or 256;c.leg=1;c.lastkey=None
            elif o==0xDB: c.porta=0
            elif o==0xDC: c.fix=max(1,min(255,s8(a[0])+c.last)) if a[0] else 0
            elif o==0xE8: c.e('tempo',u16(a))
            elif o==0xE9: c.e('tslide',a[0] or 256,a[1]|a[2]<<8)
            elif o==0xEC: c.drum=c.p+struct.unpack_from('<h',b,p+1)[0]
            elif o==0xED: c.drum=None
            elif o==0xFD and a[0] and a[1]: c.e('sig',a[0],a[1])
        c.off();c.end=c.t;return c
    pbs=None;last=0
K=17361/4233600
def vlq(n):
    r=[n&127];n>>=7
    while n: r.append(n&127|128);n>>=7
    return bytes(reversed(r))
def tempo_us(t): return max(1,min(0xffffff,int(48*65536/max(t,1)*K*1e6)))
def midi(path,chs,end,name,bank_,loop=None,t0=0xffff):
    trk=[];con=[(0,b'\xff\x03'+vlq(len(name))+name)];T=t0;tl=[]
    for c in chs:
        for e in c.ev:
            if e[1] in('tempo','tslide','sig') and e[0]<=end: tl.append(e)
    tl.sort(key=lambda e:e[0])
    if not any(e[1]=='tempo' and e[0]==0 for e in tl): con.append((0,b'\xff\x51\3'+tempo_us(T).to_bytes(3,'big')))
    for i,e in enumerate(tl):
        if e[1]=='tempo': T=e[2];con.append((e[0],b'\xff\x51\3'+tempo_us(T).to_bytes(3,'big')))
        elif e[1]=='tslide':
            nxt=next((x[0] for x in tl[i+1:] if x[1]!='sig'),1<<30);n=e[2]
            a=T
            for k in range(1,n+1):
                if e[0]+k>nxt: break
                T=a+(e[3]-a)*k/n
                if k%3==0 or k==n: con.append((e[0]+k,b'\xff\x51\3'+tempo_us(T).to_bytes(3,'big')))
        else:
            d=round(math.log2(192/e[2])) if 192%e[2]==0 and math.log2(192/e[2])%1==0 else None
            if d is not None: con.append((e[0],bytes([255,0x58,4,e[3],d,24,8])))
    if loop:
        con+=[(loop[0],b'\xff\x06\x09loopStart'),(loop[1],b'\xff\x06\x07loopEnd')]
    out=[con]
    for i,c in enumerate(chs):
        m=i%15;m+=m>=9;ev=[(0,b'\xff\x21\1'+bytes([i//15]))]
        if bank_: ev.append((0,bytes([0xB0|m,0,0])))
        ev+=[(0,bytes([0xB0|m,a,v])) for a,v in((101,0),(100,0),(6,24),(38,0),(91,0))];held=None
        for e in c.ev:
            if e[0]>end: break
            k=e[1]
            if k=='on':
                if e[0]>=end: break
                ev.append((e[0],bytes([0x90|m,e[2],100])));held=e[2]
            elif k=='off': ev.append((e[0],bytes([0x80|m,e[2],0])));held=None
            elif k=='cc': ev.append((e[0],bytes([0xB0|m,e[2],e[3]])))
            elif k=='bend': ev.append((e[0],bytes([0xE0|m,e[2]&127,e[2]>>7])))
            elif k=='prog':
                if bank_ is not None: ev.append((e[0],bytes([0xB0|m,0,1 if bank_ and e[2]>=53 else 0])))
                ev.append((e[0],bytes([0xC0|m,e[2]&127])))
        if held is not None: ev.append((end,bytes([0x80|m,held,0])))
        out.append(ev)
    d=struct.pack('>4sIHHH',b'MThd',6,1,len(out),48)
    for ev in out:
        ev.sort(key=lambda e:e[0]);t=0;s=bytearray()
        for a,x in ev: s+=vlq(a-t)+x;t=a
        s+=vlq(max(0,end-t))+b'\xff\x2f\0';d+=b'MTrk'+struct.pack('>I',len(s))+bytes(s)
    open(path,'wb').write(d)
def secs(chs,end,t0=0xffff):
    tl=sorted([e for c in chs for e in c.ev if e[1]=='tempo'],key=lambda e:e[0]);T=t0;t=0;s=0
    for e in tl:
        if e[0]>end: break
        s+=(e[0]-t)*65536/max(T,1)*K;t=e[0];T=e[2]
    return s+(end-t)*65536/max(T,1)*K
def song(b,cap=60000):
    m=u32(b,16)&0xffffff;p=20;chs=[]
    for i in range(24):
        if m>>i&1: o=u16(b,p);p+=2;chs.append(Ch(b,p+o,cap,False).run())
    st=pr=0;fin=0
    for c in chs:
        if c.end<cap: fin=max(fin,c.end);continue
        best=(0,0)
        for l,h in c.jumps.items():
            g=[y-x for x,y in zip(h,h[1:]) if y>cap//2]
            if g: best=max(best,(max(g),h[0]))
        if best[0]: pr=max(pr,best[0]);st=max(st,best[1]-best[0])
    st=max(0,st);end=st+2*pr if pr else fin or cap
    end=max(end,fin)
    return chs,end,(st,st+pr) if pr else None
def collect():
    names={int(k):tuple(v) for k,v in json.load(open(H+'/musicas.json')).items()};got={}
    def scan(b,src):
        p=-1
        while (p:=b.find(b'AKAO',p+1))>=0:
            if p+20>len(b): break
            i,l=struct.unpack_from('<HH',b,p+4)
            if p+16+l<=len(b) and 0<i<100 and b[p+10]==0x96: got.setdefault(i,{}).setdefault(b[p:p+16+l],[]).append(src)
    for f in sorted(glob.glob(O+'/*/*')):
        if f.endswith(('.MOV','.STR','.BOT','.MAP','.MIM','.BSX')) or '/SOUND/' in f: continue
        d=open(f,'rb').read();n=os.path.relpath(f,O)
        if n=='MINI/CHOCOBO.DAT':
            for p in(0x11a000,0x11a800,0x11b000,0x11b800): scan(lzs(d,p),n)
        elif is_lzs(d): scan(lzs(d),n)
        else: scan(d,n)
    return names,got
if __name__=='__main__' and len(sys.argv)<4:
    for d in('amostras','musica_midi','efeitos_midi'): os.makedirs(f'{A}/{d}',exist_ok=True)
    b1,b2=bank('INSTR'),bank('INSTR2');b2={k+53:v for k,v in b2.items()}
    for n,r in(('INSTR',b1),('INSTR2',b2)):
        for i,q in r.items(): wav(f'{A}/amostras/{n}_{i:03d}.wav',q)
    sf2(f'{A}/FF7_PSX.sf2',[('INSTR',b1),('INSTR2',b2)]);print('amostras',len(b1),len(b2),'loop',sum(q['loop'] is not None for q in b1.values()))
    names,got=collect();rows=[];used=set()
    for i in sorted(got):
        for k,(s,src) in enumerate(got[i].items()):
            nm,ti=names.get(i,('x',''));fn=f'{i:02d}_{nm}'+(f'_v{k+1}' if len(got[i])>1 else '');chs,end,lp=song(s);bk=1 if nm=='lb2' else 0
            used|={e[2] for c in chs for e in c.ev if e[1]=='prog'}
            midi(f'{A}/musica_midi/{fn}.mid',chs,end,(ti or nm).encode('ascii','replace')[:100],bk,lp);nn=sum(e[1]=='on' for c in chs for e in c.ev if e[0]<end)
            rows.append((fn,ti,len(chs),round(secs(chs,end),1),nn,[c.err for c in chs if c.err],src[0],len(src),bool(lp)))
    print(len(rows),'musicas; faltam ids',[(i,names[i][0]) for i in names if i and i not in got]);[print(*r,sep=' | ') for r in rows]
    print('instr usados sem amostra',sorted(x for x in used if x not in b1))
    d=open(O+'/SOUND/EFFECT.ALL','rb').read();c1=c2=0;er=collections.Counter()
    for i in range(1024):
        o=[u16(d,i*4),u16(d,i*4+2)]
        if i*4+4>0x1000 or o==[0xffff]*2 or o==[0,0] and i>0: continue
        chs=[Ch(d,0x1000+x,1100,True).run() for x in o if x!=0xffff and 0x1000+x<len(d)]
        n=sum(e[1]=='on' for c in chs for e in c.ev)
        for c in chs: er[c.err]+=1
        if not n: c2+=1;continue
        midi(f'{A}/efeitos_midi/efeito_{i:03d}.mid',chs,max(c.end for c in chs),b'SFX %d'%i,0,None,0x66a8);c1+=1
    print('efeitos',c1,'vazios',c2,dict(er))
