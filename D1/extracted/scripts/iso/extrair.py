"""Extrai os arquivos da imagem do CD (.bin, MODE2/2352) para uma pasta.

Uso: python3 extrair.py IMAGEM.bin PASTA_DE_SAIDA
Os filmes com som (setores XA) saem com 2336 bytes por setor, incluindo o subcabecalho; os demais, com 2048.
"""
import sys,os,struct
S=2352
def setor(f,n,q=1):
    f.seek(n*S);d=f.read(q*S)
    if len(d)!=q*S: raise SystemExit('imagem incompleta: faltam setores')
    return d
def dados(f,lba,tam):
    q=(tam+2047)//2048;d=setor(f,lba,q) if q else b''
    return b''.join(d[i*S+24:i*S+2072] for i in range(q))[:tam]
def lista(f,lba,tam,base=''):
    """(caminho, setor, tamanho, atributos XA) de todos os arquivos"""
    d=dados(f,lba,tam);p=0
    while p<len(d):
        n=d[p]
        if n==0: p=(p//2048+1)*2048;continue
        r=d[p:p+n];p+=n;l,t=struct.unpack_from('<I4xI',r,2);k=r[32];nome=r[33:33+k]
        if nome in(b'\0',b'\1'): continue
        nome=nome.decode('ascii').split(';')[0]
        if nome in('','.','..') or '/' in nome or '\\' in nome: raise SystemExit('nome invalido no disco: '+repr(nome))
        su=r[33+k+(k+1)%2:];xa=struct.unpack_from('>H',su,4)[0] if su[6:8]==b'XA' else 0
        if r[25]&2: yield from lista(f,l,t,base+nome+'/')
        else: yield base+nome,l,t,xa
def extrair(imagem,saida):
    with open(imagem,'rb') as f:
        v=setor(f,16)
        if v[:12]!=b'\0'+b'\xff'*10+b'\0' or v[25:30]!=b'CD001': raise SystemExit('nao e uma imagem MODE2/2352 (.bin): '+imagem)
        l,t=struct.unpack_from('<I4xI',v,24+156+2);n=0
        for nome,lba,tam,xa in lista(f,l,t):
            p=os.path.join(saida,*nome.split('/'));os.makedirs(os.path.dirname(p),exist_ok=True)
            with open(p,'wb') as o:
                if xa&0x3000:  # Form 2 ou intercalado
                    q=(tam+2047)//2048
                    for i in range(0,q,512):
                        k=min(512,q-i);d=setor(f,lba+i,k)
                        for j in range(k): o.write(d[j*S+16:j*S+2352])
                else: o.write(dados(f,lba,tam))
            n+=1
    return n
if __name__=='__main__':
    if len(sys.argv)!=3: sys.exit(__doc__)
    if os.path.exists(sys.argv[2]) and os.listdir(sys.argv[2]): sys.exit('A pasta de saida precisa estar vazia: '+sys.argv[2])
    print(extrair(sys.argv[1],sys.argv[2]),'arquivos extraidos')
