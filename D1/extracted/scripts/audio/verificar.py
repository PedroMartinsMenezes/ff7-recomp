"""Procura audio mudo, estourado ou com silencios longos.  Uso: python3 verificar.py PASTA_DE_SAIDA"""
import sys,os,glob,subprocess,wave; import numpy as np; from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import caminhos
X,FF=sys.argv[1],caminhos.ffmpeg()
def m(p):
    if p.endswith('.wav'):
        w=wave.open(p);d=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,w.getnchannels())
    else: d=np.frombuffer(subprocess.run([FF,'-v','error','-i',p,'-f','s16le','-ar','44100','-'],capture_output=True).stdout,'<i2').reshape(-1,2)
    if not len(d): return (os.path.basename(p),0,0,0,0,0)
    n=len(d);a=np.abs(d.astype('i4')).max(1);sec=a[:n//44100*44100].reshape(-1,44100).max(1) if n>=44100 else a.max(keepdims=True);q=sec>60;gap=mx=0
    for v in q[:-8]: gap=0 if v else gap+1;mx=max(mx,gap)
    return (os.path.basename(p),n/44100,int(a.max()),float((a>=32767).mean()),mx,float(np.sqrt((d.astype('f4')**2).mean())))
if __name__=='__main__':
    with Pool(3) as p:
        for d,e in(('musica','flac'),('efeitos','wav')):
            if not glob.glob(f'{X}/audio/{d}/*.{e}'): continue
            R=p.map(m,sorted(glob.glob(f'{X}/audio/{d}/*.{e}')),4);print(d,len(R),'min total %.0f'%(sum(r[1] for r in R)/60),'dur %.2f..%.1f'%(min(r[1] for r in R),max(r[1] for r in R)));print(' vazios/baixos',[(r[0],r[2]) for r in R if r[2]<300]);print(' clip',[(r[0],r[3]) for r in R if r[3]>1e-4]);
            if e=='flac': print(' silencio>4s',[(r[0],r[4]) for r in R if r[4]>4])
