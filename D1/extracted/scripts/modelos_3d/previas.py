"""Gera imagens dos modelos GLB.

Exemplos:
  python3 previas.py CLOUD.glb -o fotos
  python3 previas.py ../../modelos_3d/inimigos -o fotos --tamanho 800 --giro 60 --transparente
  python3 previas.py CLOUD.glb -o fotos --animacao anim_02 --quadro 10
"""
import sys,os,glob,argparse
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import rend
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('entrada',nargs='+',help='arquivos .glb ou pastas');p.add_argument('-o','--saida',required=True,help='pasta das imagens')
    p.add_argument('--tamanho',type=int,default=320,help='lado em pixels');p.add_argument('--giro',type=float,default=25,help='graus na horizontal')
    p.add_argument('--inclinacao',type=float,default=8,help='graus para cima');p.add_argument('--fundo',default='5a6473',help='cor hexadecimal')
    p.add_argument('--transparente',action='store_true');p.add_argument('--animacao',help='nome ou numero; padrao: a primeira');p.add_argument('--quadro',type=int,default=0)
    p.add_argument('--sem-ceu',action='store_true',help='oculta ceu_ e chao_ das arenas')
    a=p.parse_args();os.makedirs(a.saida,exist_ok=True);F=[]
    for e in a.entrada:F+=sorted(glob.glob(os.path.join(glob.escape(e),'*.glb'))) if os.path.isdir(e) else [e]
    bg=None if a.transparente else tuple(bytes.fromhex(a.fundo.lstrip('#')))
    for f in F:
        d=rend.Doc(f);N=[x['name'] for x in d.j.get('animations',[])];an=0 if N else None
        if a.animacao is not None:
            if a.animacao in N:an=N.index(a.animacao)
            elif a.animacao.isdigit() and int(a.animacao)<len(N):an=int(a.animacao)
            else:print('sem essa animacao:',f,'- disponiveis:',', '.join(N[:20]));continue
        s=os.path.join(a.saida,os.path.basename(f)[:-4]+'.png')
        d.draw(an,a.quadro,yaw=a.giro,pitch=a.inclinacao,W=a.tamanho,H=a.tamanho,bg=bg,nosky=a.sem_ceu).save(s,optimize=True);print(s)
