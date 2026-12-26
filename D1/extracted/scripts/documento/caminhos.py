"""Pastas usadas pelos scripts e compilacao da parte em C."""
import os,subprocess
AQUI=os.path.dirname(os.path.abspath(__file__))
# padrao: a pasta original/ ao lado de extracted/; mude com a variavel FF7_ORIGINAL
ORIGINAL=os.path.abspath(os.environ.get('FF7_ORIGINAL') or os.path.join(AQUI,'..','..','..','original'))
def lib(nome):
    c,so=os.path.join(AQUI,nome+'.c'),os.path.join(AQUI,nome+'.so')
    if not os.path.exists(so) or os.path.getmtime(so)<os.path.getmtime(c):
        t=f'{so}.{os.getpid()}';subprocess.run(['gcc','-O2','-shared','-fPIC','-o',t,c],check=True);os.replace(t,so)
    return so
