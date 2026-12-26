"""Le do jogo os nomes dos inimigos e dos cenarios.  Uso interno: nomes.py ORIGINAL NOMES.json"""
import sys,os,glob,json,collections; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from ff7 import *
O,SAIDA=sys.argv[1:3]
def txt(b):
    r=''
    for c in b:
        if c==255: break
        if c<0x5f: r+=chr(c+32)
        elif c==0xe7: r+='|'
        elif c==0xe2: r+=', '
        elif c==0x6e-0: r+='é'
        else: r+='~%02x'%c
    return r
d=open(O+'/BATTLE/SCENE.BIN','rb').read();E=collections.defaultdict(set);n=0;sizes=set()
for blk in range(0,len(d),0x2000):
    P=[u32(d,blk+4*i) for i in range(16)]
    for q in P:
        if q==0xffffffff: break
        try: b,_=gz(d,blk+q*4)
        except Exception as x: print('scene err',n,x);n+=1;continue
        n+=1;sizes.add(len(b))
        for i in range(3):
            e=u16(b,2*i)
            if e!=0xffff: E[e].add(txt(b[0x298+184*i:0x298+184*i+32]).strip())
F={};bad=[]
for f in sorted(glob.glob(O+'/FIELD/*.DAT')):
    k=os.path.basename(f)[:-4];b=lzs(open(f,'rb').read())
    try:
        o=u32(b)-28;s=b[28:28+0+u32(b,4)-u32(b)];ne,nm=s[2],s[3];so,na=u16(s,4),u16(s,6);cr=s[16:24].split(b'\0')[0].decode('latin1');inn=s[24:32].split(b'\0')[0].decode('latin1')
        base=32+8*ne+4*na;tn=u16(s,so);T=[txt(s[so+u16(s,so+2+2*i):][:400]) for i in range(tn)]
        code=s[base+64*ne:so];c=collections.Counter()
        for i in range(len(code)-1):
            if code[i]==0x43 and code[i+1]<tn:
                t=T[code[i+1]]
                if 1<len(t)<28 and '|' not in t and '~' not in t and t[0] not in '"(' and t.strip(): c[t.strip()]+=1;break
        F[k]=(c.most_common(1)[0][0] if c else '',cr,inn,ne,tn,len(b))
    except Exception as x: bad.append((k,len(b),repr(x)[:50]))
json.dump({'E':{k:sorted(v) for k,v in E.items()},'F':F},open(SAIDA,'w'))
