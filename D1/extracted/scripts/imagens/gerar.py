"""Gera todas as imagens.  Uso: python3 gerar.py PASTA_DE_SAIDA"""
import sys,os,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import caminhos
if __name__=='__main__':
    if len(sys.argv)!=2: sys.exit(__doc__)
    D=caminhos.saida(sys.argv[1]);caminhos.lib('lzs')
    P=[subprocess.Popen([sys.executable,os.path.join(caminhos.AQUI,s),caminhos.ORIGINAL,D]) for s in('cenarios.py','texturas.py')]
    sys.exit(max([p.wait() for p in P]))
