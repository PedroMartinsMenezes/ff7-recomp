"""Gera toda a pasta extracted/ a partir da imagem do CD.

Uso: python3 gerar_tudo.py [IMAGEM.bin]
Sem argumento, usa o unico arquivo .bin da pasta do disco (D1/).
Etapas ja concluidas sao puladas; se for interrompido, basta rodar de novo.
"""
import sys,os,glob,shutil,subprocess,importlib.util
AQUI=os.path.dirname(os.path.abspath(__file__));X=os.path.dirname(AQUI);DISCO=os.path.dirname(X);ORIG=os.path.join(DISCO,'original');TMP=os.path.join(X,'.gerando')
# (nome, script, pastas que a etapa produz); '' = o conteudo todo vai para modelos_3d
ETAPAS=[('imagens','imagens/gerar.py',['imagens']),('video','video/gerar.py',['video','audio/filmes_xa']),
 ('audio','audio/gerar.py',['audio/'+x for x in('musica','efeitos','musica_midi','efeitos_midi','amostras','FF7_PSX.sf2')]),
 ('modelos','modelos_3d/gerar.py',['modelos_3d/'+x for x in('personagens_batalha','armas','inimigos','cenarios_de_batalha','personagens_campo','personagens_secundarios','objetos_de_campo','invocacoes','magias','efeitos_de_magias','mapa_mundi','minigames','previas','visualizar','catalogo.html')])]
def roda(*a):
    r=subprocess.run([sys.executable,*a],env={**os.environ,'FF7_ORIGINAL':ORIG})
    if r.returncode: sys.exit('Falhou: '+a[0])
def mover(de,para):
    os.makedirs(os.path.dirname(para),exist_ok=True);os.rename(de,para)
if __name__=='__main__':
    if len(sys.argv)>2 or sys.argv[1:] in(['-h'],['--help']): sys.exit(__doc__)
    if not shutil.which('gcc'): sys.exit('gcc nao encontrado')
    for m in('numpy','PIL','imageio_ffmpeg'):
        if not importlib.util.find_spec(m): sys.exit(f'Falta o pacote {m}: pip install -r requirements.txt')
    if os.path.exists(TMP): shutil.rmtree(TMP)
    os.makedirs(TMP)
    if os.path.exists(ORIG+'/SYSTEM.CNF'): print('== original: ja existe',flush=True)
    else:
        L=sys.argv[1:] or glob.glob(glob.escape(DISCO)+'/*.bin')
        if len(L)!=1: sys.exit(f'Informe a imagem do CD ou deixe um unico .bin em {DISCO}')
        print('== original',flush=True);t=TMP+'/original';roda(AQUI+'/iso/extrair.py',os.path.abspath(L[0]),t);os.makedirs(ORIG,exist_ok=True)
        for n in sorted(os.listdir(t),key=lambda n:n=='SYSTEM.CNF'):  # SYSTEM.CNF por ultimo: marca que terminou
            d=os.path.join(ORIG,n)
            if os.path.isdir(d): shutil.rmtree(d)
            mover(os.path.join(t,n),d)
    for nome,script,saidas in ETAPAS:
        falta=[s for s in saidas if not os.path.exists(os.path.join(X,s))]
        if not falta: print(f'== {nome}: ja existe',flush=True);continue
        print(f'== {nome}',flush=True);t=os.path.join(TMP,nome);roda(os.path.join(AQUI,script),t)
        for s in falta: mover(os.path.join(t,s[len('modelos_3d/'):] if nome=='modelos' else s),os.path.join(X,s))
    doc=X+'/ARQUIVOS_ORIGINAIS.md'
    if os.path.exists(doc): print('== documento: ja existe',flush=True)
    else: print('== documento',flush=True);roda(AQUI+'/documento/gerar.py',doc)
    shutil.rmtree(TMP);print('== conferencia',flush=True);roda(AQUI+'/conferir.py')
