"""Gera musicas (FLAC), efeitos (WAV), MIDI, amostras e SoundFont.

Exemplos:
  python3 gerar.py saida                      tudo (demorado)
  python3 gerar.py saida --musicas 6,8        so essas musicas
  python3 gerar.py saida --efeitos 0:50       so os efeitos 0 a 49
"""
import sys,os,subprocess,argparse
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import caminhos
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('saida');p.add_argument('--musicas');p.add_argument('--efeitos');a=p.parse_args()
    D=caminhos.saida(a.saida);caminhos.lib('lzs');tudo=not(a.musicas or a.efeitos)
    def roda(s,*x): subprocess.run([sys.executable,os.path.join(caminhos.AQUI,s),caminhos.ORIGINAL,D,*x],check=True)
    if tudo: roda('snd.py')
    if tudo or a.efeitos: roda('synth.py','sfx',a.efeitos or '0:1024','3')
    if tudo or a.musicas: roda('synth.py','song',a.musicas or '')
    subprocess.run([sys.executable,os.path.join(caminhos.AQUI,'verificar.py'),D],check=True)
