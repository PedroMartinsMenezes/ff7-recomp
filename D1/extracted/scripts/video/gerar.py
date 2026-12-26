"""Converte os filmes para MP4 e a trilha original para WAV.

Uso: python3 gerar.py PASTA_DE_SAIDA [FILME ...]     exemplo: python3 gerar.py saida OPENINGE FALLPL
"""
import sys,os,glob,struct,subprocess,tempfile,shutil
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import caminhos
from multiprocessing import Pool
X=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else ''; FF=caminhos.ffmpeg(); SY=b'\0'+b'\xff'*10+b'\0'
def run(f):
    name=os.path.splitext(os.path.basename(f))[0]; mov=f.endswith('.MOV'); ss=2336 if mov else 2048
    d=open(f,'rb').read(); n=len(d)//ss; frames=[]; cur=None; out=[]; aud=[]
    for i in range(n):
        s=d[i*ss:(i+1)*ss]; sub=s[:8] if mov else b'\1\1\x42\x80'*2; body=s[8:] if mov else s
        if mov and sub[2]&4: out.append(['a',sub,body[:2328]]);aud.append(i);continue
        if body[:4]==b'\x60\1\1\x80':
            c,t,no,sz=struct.unpack('<HHII',body[4:16])
            if c==0: cur=[bytearray(),[],sz]; frames.append(cur)
            e=['v',sub,body[:32]]; cur[0]+=body[32:2048]; cur[1].append(e); out.append(e)
    for data,secs,sz in frames:
        # drop FF7's 40-byte camera header if the bitstream magic is behind it
        if struct.unpack_from('<H',data,2)[0]!=0x3800:
            assert struct.unpack_from('<H',data,42)[0]==0x3800,f
            data=data[40:]+bytes(40); sz-=40
        for k,e in enumerate(secs): 
            h=bytearray(e[2]);struct.pack_into('<I',h,12,sz)
            e[2]=bytes(h)+bytes(data[k*2016:(k+1)*2016])
    fps='15' if n/len(frames)>=9.5 else '75/4'
    tw=tempfile.mkdtemp();tmp=f'{tw}/{name}.str'
    with open(tmp,'wb') as o:
        for _,sub,b in out: o.write((SY+b'\0\0\0\2'+sub+b).ljust(2352,b'\0'))
    o=f'{X}/video/{name}.mp4'
    base=[FF,'-hide_banner','-loglevel','error','-y','-threads','1']
    r=subprocess.run(base+['-r',fps,'-f','psxstr','-i',tmp,'-vf','scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt601,format=yuv420p','-colorspace','smpte170m','-color_range','tv','-c:v','libx264','-crf','12','-preset','medium','-threads','1','-c:a','aac','-b:a','256k','-movflags','+faststart',o],capture_output=True,text=True)
    e=r.stderr
    if aud:
        r2=subprocess.run(base+['-f','psxstr','-i',tmp,'-vn','-c:a','pcm_s16le',f'{X}/audio/filmes_xa/{name}.wav'],capture_output=True,text=True); e+=r2.stderr
        # refaz o som do MP4 em 48 kHz a partir do WAV
        m=f'{tw}/{name}.mp4';r2=subprocess.run([FF,'-nostdin','-loglevel','error','-y','-i',o,'-i',f'{X}/audio/filmes_xa/{name}.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-ar','48000','-b:a','256k','-movflags','+faststart',m],capture_output=True,text=True); e+=r2.stderr
        if r2.returncode==0: shutil.move(m,o)
        else: r=r2
    shutil.rmtree(tw)
    gaps={b-a for a,b in zip(aud,aud[1:])}
    return f'{name}: frames={len(frames)} fps={fps} audio={len(aud)} first={aud[:1]} gaps={gaps} rc={r.returncode} {e.strip()[:400]}'
if __name__=='__main__':
    if len(sys.argv)<2: sys.exit(__doc__)
    X=caminhos.saida(sys.argv[1]);os.makedirs(X+'/video');os.makedirs(X+'/audio/filmes_xa');O=caminhos.ORIGINAL;so={x.upper() for x in sys.argv[2:]}
    L=sorted([f for e in('MOV','STR') for f in glob.glob(f'{O}/MOVIE/*.{e}') if not so or os.path.basename(f)[:-4] in so],key=lambda f:-os.path.getsize(f))
    with Pool(3) as p:
        R=[]
        for r in p.imap_unordered(run,L): print(r,flush=True);R.append(r)
    ruins=[r for r in R if ' rc=0 ' not in r+' '];print('filmes',len(R),'com erro',len(ruins));sys.exit(bool(ruins) or not R)
