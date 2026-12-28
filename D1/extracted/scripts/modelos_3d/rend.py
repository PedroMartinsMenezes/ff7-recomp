import json,struct,io,ctypes,os,math
import numpy as np
from PIL import Image
import caminhos
_R=ctypes.CDLL(caminhos.lib('ras')).ras
def qm(q):
    x,y,z,w=q;return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
class Doc:
    def __init__(s,p):
        d=open(p,'rb').read();n=struct.unpack_from('<I',d,12)[0];s.j=json.loads(d[20:20+n]);s.b=d[28+n:];s.tx=[]
        for im in s.j.get('images',[]):
            v=s.j['bufferViews'][im['bufferView']];s.tx.append(np.array(Image.open(io.BytesIO(s.b[v['byteOffset']:v['byteOffset']+v['byteLength']])).convert('RGBA')))
    def acc(s,i):
        a=s.j['accessors'][i];v=s.j['bufferViews'][a['bufferView']];n={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}[a['type']]
        return np.frombuffer(s.b,{5126:'f4',5125:'u4',5123:'u2',5121:'u1'}[a['componentType']],a['count']*n,v['byteOffset']).reshape(a['count'],n)
    def tris(s,an=None,fr=0,nosky=False):
        N=[dict(x) for x in s.j['nodes']]
        if an is not None:
            A=s.j['animations'][an]
            for c in A['channels']:
                o=s.acc(A['samplers'][c['sampler']]['output']);N[c['target']['node']][c['target']['path']]=o[min(fr,len(o)-1)]
        G={}
        def go(i,M):
            L=np.eye(4);n=N[i];L[:3,:3]=qm(n.get('rotation',(0,0,0,1)))*np.array(n.get('scale',(1,1,1)));L[:3,3]=n.get('translation',(0,0,0));G[i]=M@L
            for c in n.get('children',[]):go(c,G[i])
        for i in s.j['scenes'][0]['nodes']:go(i,np.eye(4))
        out=[];ti=[];ds=[]
        for i,n in enumerate(N):
            if 'mesh' not in n or i not in G or (nosky and n.get('name','').startswith(('ceu','chao'))):continue
            if 'skin' in n:
                k=s.j['skins'][n['skin']];ib=s.acc(k['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1);JM=np.array([G[j]@ib[q] for q,j in enumerate(k['joints'])])
            for p in s.j['meshes'][n['mesh']]['primitives']:
                at=p['attributes'];V=s.acc(at['POSITION']);V=np.c_[V,np.ones(len(V))]
                V=np.einsum('nij,nj->ni',JM[s.acc(at['JOINTS_0'])[:,0]],V) if 'skin' in n else V@G[i].T
                m=s.j['materials'][p['material']];pb=m['pbrMetallicRoughness'];al=pb.get('baseColorFactor',[1,1,1,1])[3]
                c=np.clip(s.acc(at['COLOR_0'])[:,:3],0,1)**(1/2.2) if 'COLOR_0' in at else np.ones((len(V),3));uv=s.acc(at['TEXCOORD_0']) if 'TEXCOORD_0' in at else np.zeros((len(V),2))
                I=s.acc(p['indices'])[:,0];X=np.c_[V[:,:3],c,np.full(len(V),al),uv][I];out.append(X);t=pb.get('baseColorTexture');ds+=[m.get('doubleSided',False)]*(len(I)//3);ti+=[s.j['textures'][t['index']]['source'] if t else -1]*(len(I)//3)
        s.ds=np.array(ds);return np.concatenate(out),np.array(ti,'i4')
    def draw(s,an=None,fr=0,yaw=30,pitch=12,W=240,H=240,bg=(90,100,115),nosky=False):
        if bg is None:  # fundo transparente: compara o desenho sobre preto e sobre branco
            k,w=[np.asarray(s.draw(an,fr,yaw,pitch,W,H,(v,)*3,nosky)).astype(float) for v in(0,255)]
            a=1-(w-k).max(2)/255;return Image.fromarray(np.dstack([np.clip(k/np.maximum(a,1e-6)[...,None],0,255),a*255]).round().astype('u1'))
        X,ti=s.tris(an,fr,nosky);X=X.astype('f4').copy();a,b=math.radians(yaw),math.radians(pitch)
        R=np.array([[1,0,0],[0,math.cos(b),-math.sin(b)],[0,math.sin(b),math.cos(b)]])@np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]])
        P=X[:,:3]@R.T;lo,hi=P.min(0),P.max(0);k=.94*min(W/max(hi[0]-lo[0],1e-6),H/max(hi[1]-lo[1],1e-6));m=(lo+hi)/2
        X[:,0]=(P[:,0]-m[0])*k+W/2;X[:,1]=H/2-(P[:,1]-m[1])*k;X[:,2]=P[:,2]
        Q=X.reshape(-1,3,9);A=(Q[:,1,0]-Q[:,0,0])*(Q[:,2,1]-Q[:,0,1])-(Q[:,1,1]-Q[:,0,1])*(Q[:,2,0]-Q[:,0,0]);kp=s.ds|(A<0);X=Q[kp].reshape(-1,9);ti=ti[kp]
        rgb=np.ones((H,W,3),'f4')*np.array(bg,'f4');z=np.full((H,W),-1e9,'f4');X=np.ascontiguousarray(X,'f4')
        n=len(s.tx);tp=(ctypes.c_char_p*max(n,1))();keep=[t.tobytes() for t in s.tx]
        for i,t in enumerate(keep):tp[i]=t
        tw=np.array([t.shape[1] for t in s.tx]or[0],'i4');th=np.array([t.shape[0] for t in s.tx]or[0],'i4');v=ctypes.c_void_p
        _R(len(ti),X.ctypes.data_as(v),ti.ctypes.data_as(v),tp,tw.ctypes.data_as(v),th.ctypes.data_as(v),W,H,rgb.ctypes.data_as(v),z.ctypes.data_as(v))
        return Image.fromarray(np.clip(rgb,0,255).astype('u1'))
def mosaico(p,W=320,n=16,yaw=30,pitch=25,bg=(90,100,115)):
    """imagem com as malhas de um GLB lado a lado, cada uma no seu tamanho maximo"""
    d=Doc(p);N=d.j['scenes'][0]['nodes'][:n];k=math.ceil(len(N)**.5);c=W//k;im=Image.new('RGB',(W,W),bg)
    for i,x in enumerate(N):d.j['scenes'][0]['nodes']=[x];im.paste(d.draw(None,0,yaw,pitch,c,c,bg),(i%k*c,i//k*c))
    return im
