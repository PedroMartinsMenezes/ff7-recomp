"""Compara a pasta extracted/ com a lista de referencia (manifesto.sha256).

Uso: python3 conferir.py            confere
     python3 conferir.py --criar    refaz a lista com os arquivos atuais
"""
import sys,os,hashlib
from concurrent.futures import ThreadPoolExecutor
AQUI=os.path.dirname(os.path.abspath(__file__));X=os.path.dirname(AQUI);M=AQUI+'/manifesto.sha256'
def arquivos():
    for p in('ARQUIVOS_ORIGINAIS.md','imagens','video','audio','modelos_3d'):
        a=os.path.join(X,p)
        if os.path.isfile(a): yield p
        for d,_,F in os.walk(a):
            for f in F:
                r=os.path.relpath(os.path.join(d,f),X).replace(os.sep,'/')
                if r!='modelos_3d/README.md': yield r
def soma(r):
    h=hashlib.sha256()
    with open(os.path.join(X,r),'rb') as f:
        while b:=f.read(1<<20): h.update(b)
    return r,h.hexdigest()
if __name__=='__main__':
    if sys.argv[1:] not in([],['--criar']): sys.exit(__doc__)
    with ThreadPoolExecutor(4) as e: A=dict(e.map(soma,sorted(arquivos())))
    if sys.argv[1:]:
        with open(M,'w',encoding='utf-8',newline='\n') as o: o.writelines(f'{h}  {r}\n' for r,h in A.items())
        print(len(A),'arquivos na lista');sys.exit()
    R={l[66:].rstrip('\n'):l[:64] for l in open(M,encoding='utf-8')}
    fa=[r for r in R if r not in A];di=[r for r in R if r in A and A[r]!=R[r]];ex=[r for r in A if r not in R]
    print(f'iguais {len(R)-len(fa)-len(di)} de {len(R)}; faltando {len(fa)}; diferentes {len(di)}; a mais {len(ex)}')
    for t,l in(('falta',fa),('diferente',di),('a mais',ex)):
        for r in l[:20]: print(' ',t+':',r)
    sys.exit(bool(fa or di or ex))
