"""Pastas usadas pelos scripts, compilacao da parte em C e localizacao do ffmpeg."""
import os,subprocess,shutil
AQUI=os.path.dirname(os.path.abspath(__file__))
# padrao: a pasta original/ ao lado de extracted/; mude com a variavel FF7_ORIGINAL
ORIGINAL=os.path.abspath(os.environ.get('FF7_ORIGINAL') or os.path.join(AQUI,'..','..','..','original'))
def lib(nome):
    c,so=os.path.join(AQUI,nome+'.c'),os.path.join(AQUI,nome+'.so')
    if not os.path.exists(so) or os.path.getmtime(so)<os.path.getmtime(c):
        t=f'{so}.{os.getpid()}';subprocess.run(['gcc','-O2','-shared','-fPIC','-o',t,c],check=True);os.replace(t,so)
    return so
def ffmpeg():
    """variavel FFMPEG, pacote imageio-ffmpeg ou ffmpeg instalado"""
    if os.environ.get('FFMPEG'): return os.environ['FFMPEG']
    try:
        import imageio_ffmpeg;return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError: pass
    f=shutil.which('ffmpeg')
    if not f: raise SystemExit('ffmpeg nao encontrado: instale o pacote imageio-ffmpeg')
    return f
def saida(d):
    """confere a pasta original e exige pasta de saida vazia"""
    d=os.path.abspath(d)
    if not os.path.isdir(ORIGINAL+'/FIELD'): raise SystemExit('Pasta original nao encontrada: '+ORIGINAL)
    if os.path.exists(d) and os.listdir(d): raise SystemExit('A pasta de saida precisa estar vazia: '+d)
    os.makedirs(d,exist_ok=True);return d
