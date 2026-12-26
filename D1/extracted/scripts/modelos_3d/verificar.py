"""Verifica a estrutura dos GLB.  Uso: python3 verificar.py PASTA_MODELOS"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import rend,glob,os,struct,json,numpy as np,collections
from concurrent.futures import ProcessPoolExecutor
def f(p):
    e=[];d=open(p,'rb').read();m,v,L=struct.unpack_from('<4sII',d);n=struct.unpack_from('<I',d,12)[0]
    if m!=b'glTF' or v!=2 or L!=len(d):e.append('cab')
    D=rend.Doc(p);j=D.j;bl=struct.unpack_from('<I',d,20+n)[0]
    if j['buffers'][0]['byteLength']!=bl:e.append('buf')
    S={5126:4,5125:4,5123:2,5121:1};T={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
    for i,a in enumerate(j['accessors']):
        w=j['bufferViews'][a['bufferView']]
        if a['count']*S[a['componentType']]*T[a['type']]>w['byteLength'] or w['byteOffset']+w['byteLength']>bl or w['byteOffset']%4:e.append('acc')
        x=D.acc(i)
        if x.dtype=='f4' and not np.isfinite(x).all():e.append('nan')
        if 'min' in a and not np.allclose(x.min(0),a['min']):e.append('min')
    for me in j['meshes']:
        for p2 in me['primitives']:
            c=j['accessors'][p2['attributes']['POSITION']]['count']
            if D.acc(p2['indices']).max()>=c:e.append('idx')
            if 'JOINTS_0' in p2['attributes'] and D.acc(p2['attributes']['JOINTS_0']).max()>=len(j['skins'][0]['joints']):e.append('jnt')
    par=collections.Counter(c for x in j['nodes'] for c in x.get('children',[]))
    if par and max(par.values())>1:e.append('pai')
    A=j.get('animations',[])
    for a in A:
        for s in a['samplers']:
            if j['accessors'][s['input']]['count']!=j['accessors'][s['output']]['count']:e.append('anim')
        for c in a['channels']:
            if c['target']['path']=='rotation':
                q=np.linalg.norm(D.acc(a['samplers'][c['sampler']]['output']),axis=1)
                if abs(q-1).max()>1e-3:e.append('quat')
    # extensao da malha em repouso x meio das animacoes
    r=0
    if A:
        X=D.tris(None)[0][:,:3];s0=np.ptp(X,0).max()
        for k in range(0,len(A),max(1,len(A)//5)):
            nn=j['accessors'][A[k]['samplers'][1]['output']]['count'];Y=D.tris(k,nn//2)[0][:,:3];r=max(r,np.ptp(Y,0).max()/s0)
    return os.path.basename(p),sorted(set(e)),len(A),round(float(r),2)
def verificar(D,n=4):
    F=glob.glob(D+'/*/*.glb')
    with ProcessPoolExecutor(n) as x:R=list(x.map(f,F,chunksize=8))
    ruins=[r for r in R if r[1]];print(len(R),'modelos,',sum(r[2] for r in R),'animacoes,',len(ruins),'com erro',ruins[:10]);return int(bool(ruins) or not R)
if __name__=='__main__':sys.exit(verificar(sys.argv[1]))
