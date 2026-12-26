"""Gera o ARQUIVOS_ORIGINAIS.md.

Uso: python3 gerar.py SAIDA.md [PASTA_DOS_CENARIOS]
A pasta dos cenarios (padrao: extracted/imagens/cenarios) informa quais deles tem imagem de fundo.
"""
import sys,os,subprocess,tempfile
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import caminhos
if __name__=='__main__':
    if len(sys.argv) not in(2,3): sys.exit(__doc__)
    S=os.path.abspath(sys.argv[1]);F=os.path.abspath(sys.argv[2] if len(sys.argv)>2 else os.path.join(caminhos.AQUI,'..','..','imagens','cenarios'));O=caminhos.ORIGINAL
    if os.path.exists(S): sys.exit('O arquivo de saida ja existe: '+S)
    if not os.path.isdir(O+'/FIELD'): sys.exit('Pasta original nao encontrada: '+O)
    if not os.path.isdir(F) or not any(x.endswith('.png') for x in os.listdir(F)): sys.exit('Imagens dos cenarios nao encontradas (gere com imagens/gerar.py): '+F)
    def roda(s,*x): subprocess.run([sys.executable,os.path.join(caminhos.AQUI,s),*x],check=True)
    with tempfile.TemporaryDirectory() as t:
        roda('nomes.py',O,t+'/nomes.json');roda('tabelas.py',O,t+'/d.md',t+'/nomes.json',F);roda('secoes.py',t+'/d.md');roda('subsecoes.py',t+'/d.md')
        open(S,'x',encoding='utf-8').write(open(t+'/d.md',encoding='utf-8').read())
    print('gerado',S)
