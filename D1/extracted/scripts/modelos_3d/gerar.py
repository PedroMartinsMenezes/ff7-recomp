"""Gera todos os modelos 3D, as previas e o catalogo.  Uso: python3 gerar.py PASTA_DE_SAIDA [processos]"""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import caminhos,indexar,converter,extras,catalogo,verificar
if __name__=='__main__':
    if len(sys.argv)<2:sys.exit(__doc__)
    D=os.path.abspath(sys.argv[1]);n=int(sys.argv[2]) if len(sys.argv)>2 else 4
    if os.path.exists(D) and os.listdir(D):sys.exit('A pasta de saida precisa estar vazia: '+D)
    if not os.path.isdir(caminhos.ORIGINAL+'FIELD'):sys.exit('Pasta original nao encontrada: '+caminhos.ORIGINAL)
    L=indexar.indexar(n);Q,dup=converter.converter(D,L,n);Q+=extras.extras(D,n);catalogo.catalogo(D,Q,dup,n);sys.exit(verificar.verificar(D,n))
