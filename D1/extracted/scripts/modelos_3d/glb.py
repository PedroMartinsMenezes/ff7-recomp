import struct,json,io,math
import numpy as np
from PIL import Image
C=np.diag([1.,-1.,-1.])
def lin(c):
    c=c/255;return c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4
LIN=[lin(i) for i in range(256)]
def rot(x,y,z):
    a=2*math.pi/4096;x*=a;y*=a;z*=a
    cx,sx,cy,sy,cz,sz=math.cos(x),math.sin(x),math.cos(y),math.sin(y),math.cos(z),math.sin(z)
    # Ry*Rx*Rz
    return np.array([[cy*cz+sy*sx*sz,-cy*sz+sy*sx*cz,sy*cx],[cx*sz,cx*cz,-sx],[-sy*cz+cy*sx*sz,sy*sz+cy*sx*cz,cy*cx]])
def quats(E):
    """E (n,3) angulos do jogo -> quaternions gltf xyzw (Ry*Rx*Rz, conjugado por C)"""
    h=np.asarray(E,float)*math.pi/4096;s=np.sin(h);c=np.cos(h);sx,sy,sz=s.T;cx,cy,cz=c.T
    w=cy*cx*cz+sy*sx*sz;x=cy*sx*cz+sy*cx*sz;y=sy*cx*cz-cy*sx*sz;z=cy*cx*sz-sy*sx*cz
    q=np.stack([x,-y,-z,w],1)
    for i in range(1,len(q)):
        if q[i]@q[i-1]<0:q[i]=-q[i]
    return q
class GLB:
    def __init__(s):
        s.b=bytearray();s.j={'asset':{'version':'2.0','generator':'ff7psx'},'scene':0,'scenes':[{'nodes':[]}],'nodes':[],'bufferViews':[],'accessors':[]};s.tc={}
    def view(s,d,target=None):
        while len(s.b)%4:s.b.append(0)
        v={'buffer':0,'byteOffset':len(s.b),'byteLength':len(d)}
        if target:v['target']=target
        s.b+=d;s.j['bufferViews'].append(v);return len(s.j['bufferViews'])-1
    def acc(s,a,typ,target=None,mm=False,norm=False):
        a=np.asarray(a);ct={'float32':5126,'uint32':5125,'uint16':5123,'uint8':5121}[a.dtype.name]
        d={'bufferView':s.view(a.tobytes(),target),'componentType':ct,'count':len(a),'type':typ}
        if norm:d['normalized']=True
        if mm:
            d['min']=np.atleast_1d(a.min(0)).tolist();d['max']=np.atleast_1d(a.max(0)).tolist()
        s.j['accessors'].append(d);return len(s.j['accessors'])-1
    def tex(s,im,name):
        f=io.BytesIO();im.save(f,'PNG',optimize=True);v=s.view(f.getvalue())
        s.j.setdefault('samplers',[{'magFilter':9728,'minFilter':9729,'wrapS':33071,'wrapT':33071}])
        s.j.setdefault('images',[]).append({'bufferView':v,'mimeType':'image/png','name':name})
        s.j.setdefault('textures',[]).append({'sampler':0,'source':len(s.j['images'])-1});return len(s.j['textures'])-1
    def mat(s,name,tex=None,mode=None,double=False,alpha=1.):
        p={'metallicFactor':0,'roughnessFactor':1}
        if tex is not None:p['baseColorTexture']={'index':tex}
        if alpha<1:p['baseColorFactor']=[1,1,1,alpha]
        m={'name':name,'pbrMetallicRoughness':p,'extensions':{'KHR_materials_unlit':{}}}
        if mode:m['alphaMode']=mode
        if double:m['doubleSided']=True
        s.j['extensionsUsed']=['KHR_materials_unlit'];s.j.setdefault('materials',[]).append(m);return len(s.j['materials'])-1
    def prims(s,G,skin=True):
        """G: {mat: [ (pos,joint,uv,col) *3n ]}"""
        o=[]
        for m,L in G.items():
            D={};I=[]
            for v in L:I.append(D.setdefault(v,len(D)))
            K=list(D);at={'POSITION':s.acc(np.array([k[0] for k in K],'f4'),'VEC3',34962,True)}
            if K[0][2] is not None:at['TEXCOORD_0']=s.acc(np.array([k[2] for k in K],'f4'),'VEC2',34962)
            if K[0][3] is not None:at['COLOR_0']=s.acc(np.array([[LIN[c] for c in k[3]] for k in K],'f4'),'VEC3',34962)
            if skin:
                J=np.zeros((len(K),4),'u1' if max(k[1] for k in K)<256 else 'u2');J[:,0]=[k[1] for k in K];W=np.zeros((len(K),4),'f4');W[:,0]=1
                at['JOINTS_0']=s.acc(J,'VEC4',34962);at['WEIGHTS_0']=s.acc(W,'VEC4',34962)
            o.append({'attributes':at,'indices':s.acc(np.array(I,'u4' if len(K)>65535 else 'u2'),'SCALAR',34963),'material':m})
        s.j.setdefault('meshes',[]).append({'primitives':o});return len(s.j['meshes'])-1
    def times(s,n,fps):
        if (n,fps) not in s.tc:s.tc[n,fps]=s.acc(np.arange(n,dtype='f4')/np.float32(fps),'SCALAR',None,True)
        return s.tc[n,fps]
    def anim(s,name,tracks,fps):
        """tracks: [(node,path,array)]"""
        S=[];H=[]
        for nd,path,a in tracks:
            a=np.asarray(a,'f4')
            if len(a)>1 and np.all(a==a[0]):a=a[:1]
            S.append({'input':s.times(len(a),fps),'output':s.acc(a,'VEC3' if path!='rotation' else 'VEC4'),'interpolation':'LINEAR'})
            H.append({'sampler':len(S)-1,'target':{'node':nd,'path':path}})
        s.j.setdefault('animations',[]).append({'name':name,'samplers':S,'channels':H})
    def save(s,p):
        while len(s.b)%4:s.b.append(0)
        s.j['buffers']=[{'byteLength':len(s.b)}];J=json.dumps(s.j,separators=(',',':')).encode();J+=b' '*(-len(J)%4)
        open(p,'wb').write(struct.pack('<4sIIII',b'glTF',2,28+len(J)+len(s.b),len(J),0x4E4F534A)+J+struct.pack('<II',len(s.b),0x004E4942)+s.b)
def build(path,name,bones,meshes,texf,anims,fps=15,scale=1/500,dbl=True):
    """bones [(parent|-1,len_do_pai)], meshes {bone:(V,F)}, anims [(nome,[pos(n,3)],[rot(n,nb,3)], {bone:pos})]
    texf(face)->(chave,PIL|None,modo,alpha)"""
    g=GLB();nb=len(bones)
    L=[np.array([0,0,b[1]],float) for b in bones]
    P0=[None]*nb;R0=[None]*nb;rest=anims[0] if anims else None
    for i,(par,_) in enumerate(bones):
        e=rest[2][0][i] if rest else (0,0,0)
        t=np.array(rest[1][0],float) if i==0 and rest else L[i]
        if rest and i in rest[3]:t=np.array(rest[3][i][0],float)
        r=rot(*e)
        if par<0:P0[i],R0[i]=t,r
        else:P0[i],R0[i]=P0[par]+R0[par]@t,R0[par]@r
        q=quats([e])[0]
        g.j['nodes'].append({'name':f'osso_{i:02d}','translation':(C@t*scale).tolist(),'rotation':[float(x) for x in q/np.linalg.norm(q)]})
        if par>=0:g.j['nodes'][par].setdefault('children',[]).append(i)
    M={};G={}
    for bi,(V,F) in meshes.items():
        VV=(P0[bi]+np.array(V,float).reshape(-1,3)@R0[bi].T)@C*scale;VV=[tuple(map(float,x)) for x in np.round(VV,6)]
        for f in F:
            r=texf(f)
            if r is None:continue
            key,im,mode,al,uv=r
            if key not in M:M[key]=g.mat(key,g.tex(im,key) if im is not None else None,mode,dbl,al)
            n=len(f[0]);T=((0,2,1),) if n==3 else ((0,2,1),(2,3,1))
            vs=[VV[x] for x in f[0]]
            if key=='rosto':
                q=np.array(vs);nn=np.cross(q[2]-q[0],q[1]-q[0]);nn=nn/(np.linalg.norm(nn)+1e-12)*.004;vs=[tuple(map(float,np.round(x+nn,6))) for x in q]
            for t in T:
                for k in t:G.setdefault(M[key],[]).append((vs[k],bi,uv[k] if uv else None,f[2][k] if f[2] else None))
    if not G:return None
    ib=np.zeros((nb,4,4),'f4')
    for i in range(nb):
        R=C@R0[i]@C;p=C@P0[i]*scale;ib[i,:3,:3]=R.T;ib[i,:3,3]=-R.T@p;ib[i,3,3]=1
    ms=g.prims(G);g.j['meshes'][ms]['name']=name
    g.j['skins']=[{'joints':list(range(nb)),'inverseBindMatrices':g.acc(ib.transpose(0,2,1).reshape(nb,16),'MAT4')}]
    g.j['nodes'].append({'name':name,'mesh':ms,'skin':0})
    g.j['nodes'].append({'name':'raiz','children':[i for i,b in enumerate(bones) if b[0]<0]})
    g.j['scenes'][0]['nodes']=[nb+1,nb]
    for an,pos,ro,ex in anims:
        ro=np.asarray(ro);tr=[(0,'translation',np.asarray(pos,float)@C*scale)]
        for i in range(nb):
            tr.append((i,'rotation',quats(ro[:,i])))
            if i in ex:tr.append((i,'translation',np.asarray(ex[i],float)@C*scale))
        g.anim(an,tr,fps)
    g.save(path);return sum(len(x) for x in G.values())//3

def static(path,name,parts,texf,scale=1/500,dbl=False):
    """parts [(nome,V,F[,posicao])] -> um no por parte"""
    g=GLB();M={};n=0
    for pn,V,F,*T in parts:
        VV=[tuple(map(float,x)) for x in np.round(np.array(V,float).reshape(-1,3)@C*scale,6)];G={}
        for f in F:
            r=texf(f)
            if r is None:continue
            key,im,mode,al,uv=r
            if key not in M:M[key]=g.mat(key,g.tex(im,key) if im is not None else None,mode,dbl,al)
            for t in ((0,2,1),) if len(f[0])==3 else ((0,2,1),(2,3,1)):
                for k in t:G.setdefault(M[key],[]).append((VV[f[0][k]],0,uv[k] if uv else None,f[2][k] if f[2] else None))
        if not G:continue
        n+=sum(len(x) for x in G.values())//3
        m=g.prims(G,False);g.j['meshes'][m]['name']=pn;g.j['nodes'].append({'name':pn,'mesh':m,**({'translation':T[0]} if T else {})});g.j['scenes'][0]['nodes'].append(len(g.j['nodes'])-1)
    if n:g.save(path)
    return n
