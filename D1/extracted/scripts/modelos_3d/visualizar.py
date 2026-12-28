"""Prepara os modelos para o catalogo abri-los no Babylon.js Sandbox.

Uma pagina aberta do disco nao pode ler um .glb, mas pode executar um .js ao lado dela. Por isso cada modelo ganha uma
copia compactada em visualizar/<pasta>/<nome>.js. O catalogo a coloca no endereco da sandbox, depois do '#': essa parte
do endereco fica no navegador e nao e enviada ao servidor.
"""
import sys,os,glob,json,gzip,base64,struct
from multiprocessing import Pool
LIMITE=2*1024*1024-1024  # o Chrome recusa enderecos com mais de 2 MB; a folga e para o resto do endereco
cabe=lambda b:(len(b)+2)//3*4<=LIMITE
def reduzir(d,n):
    """o mesmo GLB so com as n primeiras animacoes"""
    t=struct.unpack_from('<I',d,12)[0];j=json.loads(d[20:20+t]);bin_=d[28+t:];j['animations']=j['animations'][:n]
    if not n: del j['animations']
    A=set()
    for m in j['meshes']:
        for p in m['primitives']:
            A|=set(p['attributes'].values())|({p['indices']} if 'indices' in p else set())
            for x in p.get('targets',[]): A|=set(x.values())
    for s in j.get('skins',[]): A|={s['inverseBindMatrices']} if 'inverseBindMatrices' in s else set()
    for a in j.get('animations',[]):
        for s in a['samplers']: A|={s['input'],s['output']}
    A=sorted(A);na={v:i for i,v in enumerate(A)};ac=[j['accessors'][i] for i in A];assert not any('sparse' in a for a in ac)
    V=sorted({a['bufferView'] for a in ac}|{i['bufferView'] for i in j.get('images',[])});nv={v:i for i,v in enumerate(V)};o=bytearray();bv=[]
    for i in V:
        v=dict(j['bufferViews'][i]);p=v.get('byteOffset',0);o+=bytes(-len(o)%4);v['byteOffset']=len(o);o+=bin_[p:p+v['byteLength']];bv.append(v)
    o+=bytes(-len(o)%4)
    for a in ac+j.get('images',[]): a['bufferView']=nv[a['bufferView']]
    for m in j['meshes']:
        for p in m['primitives']:
            p['attributes']={k:na[v] for k,v in p['attributes'].items()}
            if 'indices' in p: p['indices']=na[p['indices']]
            if 'targets' in p: p['targets']=[{k:na[v] for k,v in x.items()} for x in p['targets']]
    for s in j.get('skins',[]):
        if 'inverseBindMatrices' in s: s['inverseBindMatrices']=na[s['inverseBindMatrices']]
    for a in j.get('animations',[]):
        for s in a['samplers']: s['input']=na[s['input']];s['output']=na[s['output']]
    j['accessors']=ac;j['bufferViews']=bv;j['buffers']=[{'byteLength':len(o)}]
    c=json.dumps(j,separators=(',',':'),ensure_ascii=False).encode();c+=b' '*(-len(c)%4)
    return struct.pack('<4sIIII',b'glTF',2,28+len(c)+len(o),len(c),0x4E4F534A)+c+struct.pack('<II',len(o),0x004E4942)+bytes(o)
def um(x):
    D,f=x;d=open(f,'rb').read();r=None;k=os.path.relpath(f,D)[:-4].replace(os.sep,'/')
    if not cabe(d):
        total=len(json.loads(d[20:20+struct.unpack_from('<I',d,12)[0]]).get('animations',[]))
        if not total: return k,None,True  # sem animacao para tirar: o catalogo so oferece o download
        a,b=0,total
        while a<b:
            m=(a+b+1)//2
            if cabe(reduzir(d,m)): a=m
            else: b=m-1
        d=reduzir(d,a);assert cabe(d),f;r=(a,total)
    p=f'{D}/visualizar/{k}.js';os.makedirs(os.path.dirname(p),exist_ok=True)
    with open(p,'w') as o: o.write('modelo("'+base64.b64encode(gzip.compress(d,9,mtime=0)).decode()+'")\n')
    return k,r,False
def visualizar(D,n=4):
    """grava visualizar/ e devolve {'pasta/nome':(animacoes incluidas,total)} dos reduzidos e o conjunto dos que nao cabem"""
    with Pool(n) as p: R=p.map(um,[(D,f) for f in sorted(glob.glob(D+'/*/*.glb'))],8)
    G={k for k,_,g in R if g};print('visualizar',len(R)-len(G),'sem visualizacao',sorted(G));return {k:r for k,r,_ in R if r},G
