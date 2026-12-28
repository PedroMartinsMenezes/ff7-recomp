"""Mapa-mundi, invocacoes, magias e minigames: gera os GLB e as previas dessas pastas."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import glob,hashlib,collections,traceback
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import glb,rend,mundo as W,magias as G,minigames as J
PASTAS=['invocacoes','magias','efeitos_de_magias','mapa_mundi','minigames'];D=None
INVOC={'CHOCO0':'Choco_Mog','DEBUCHO':'Chocobo_gordo','SIVA':'Shiva','IFLEET':'Ifrit','LAMU':'Ramuh','TITAN':'Titan','ODIN1':'Odin','ODIN2':'Odin_Gungnir','RIVA':'Leviathan','VAHAMUT':'Bahamut','KUJATA':'Kujata','ALEX':'Alexander',
 'PHOENIX':'Phoenix','VAHAMUT2':'Neo_Bahamut','HADES':'Hades','TUPON':'Typoon','VAHAMUT0':'Bahamut_ZERO',**{f'KNIGHT{i}':f'Cavaleiro_{i-1:02d}' for i in range(2,15)}}
MAGIA={'CONF':'pintinho','DEATH':'ceifador','JOKER1':'caveira','SENNKOKU':'caveira','MDANCE':'moguri','RAISE':'anjo','TSOL':'soldadinhos'}
# nomes dados pela aparencia: os arquivos nao os trazem
MAPA=('Cloud Tifa Cid Barret Tifa_2 Aerith Red_XIII Yuffie Cait_Sith Vincent Cid_2 chocobo Tiny_Bronco buggy barreira_da_cratera Forte_Condor foguete_de_Rocket_Town base_do_foguete Gold_Saucer canhao_de_Junon Floresta_Antiga Highwind '
 'submarino_cinza helices_da_Highwind Diamond_Weapon canhao_de_Midgar Highwind_2 Ultimate_Weapon Ruby_Weapon navio_cargueiro Gelnika reator_submarino Chave_dos_Ancioes rochas_submersas submarino_vermelho Emerald_Weapon estaca_da_neve').split()
MOTO={0:'Cloud',1:'moto_do_Cloud',2:'caminhonete',3:'moto_vermelha',6:'soldado',9:'moto_laranja',12:'Motor_Ball',13:'destrocos',14:'moto_laranja_2',17:'caminhonete_2'}
CORR={0:'chocobo',6:'Cloud',7:'joquei',8:'Tifa',9:'Joe',10:'joquei_sem_cor',16:'moguri_no_balde'}
def prev(sub,n,modo='',**k):
    g=f'{D}/{sub}/{n}.glb';p=f'{D}/previas/{sub}/{n}.png'
    if modo=='mosaico':im=rend.mosaico(g,320)
    else:
        d=rend.Doc(g);X=d.tris(None)[0][:,:3].reshape(-1,3,3).astype(float);v=np.cross(X[:,1]-X[:,0],X[:,2]-X[:,0]);y=30
        if v.sum(0)[2]<-.9*np.linalg.norm(v,axis=1).sum():y=210       # placas planas: mostra a frente, nao as costas
        a=0 if d.j.get('animations') else None
        if a==0 and np.ptp(d.tris(0,0)[0][:,:3],0).max()<.05*np.ptp(X.reshape(-1,3),0).max():a=None   # comeca encolhido
        im=d.draw(a,0,**{'yaw':y,'pitch':15,'W':320,'H':320,**k})
    im.save(p,optimize=True)
def est(R,sub,n,partes,tx,modo='',**k):
    t=glb.static(f'{D}/{sub}/{n}.glb',n,partes,tx,dbl=True)
    if t:prev(sub,n,modo,**k);R.append((sub,n,dict(tri=t)))
def art(R,sub,n,b,m,v):
    r=W.modelo(b,m,v,f'{D}/{sub}/{n}.glb',n)
    if r['tri']:prev(sub,n,yaw=35);R.append((sub,n,r))
def magia(R,f,n,sub):
    r=G.esqueleto(f,f'{D}/{sub}/{n}.glb',n);assert r['tri'];prev(sub,n,yaw=35,pitch=12);R.append((sub,n,r))
def efeito(R,f):
    n=f[:-4];r=G.soltas(f,f'{D}/efeitos_de_magias/{n}.glb',n)
    if r['tri']:prev('efeitos_de_magias',n,'mosaico');R.append(('efeitos_de_magias',n,r))
def modelos_do_mapa(R):
    vi=set();i=0
    for f,d,h in W.blocos():
        b,L=W.modelos(d,h);v=W.vram(d,h)
        for m in L:
            k=W.chave(b,m,v)
            if k in vi:continue
            vi.add(k);art(R,'mapa_mundi',f'{i:02d}_{MAPA[i]}',b,m,v);i+=1
    assert i==len(MAPA),i
def terreno(R,nome):
    f,t,c,n=W.MAPAS[nome];L=W.blocos_terreno(f);X=W.texturas(L,t)
    def faz(n2,P):R.append(('mapa_mundi',n2,dict(tri=W.terreno(f'{D}/mapa_mundi/{n2}.glb',P,X))));prev('mapa_mundi',n2,yaw=0,pitch=60)
    P=[(f'bloco_{i:02d}',L[i],i%c,i//c) for i in range(n)];faz('terreno_'+nome,P)
    if nome=='superficie':                                # o mapa inteiro e grande demais para a sandbox: sai tambem em 9 regioes
        for y in(0,1,2):
            for x in(0,1,2):faz(f'terreno_{nome}_regiao_{y*3+x+1}',[p for p in P if p[2]//3==x and (p[3]>2)+(p[3]>4)==y])
        for i,o in sorted(W.TROCA.items()):faz(f'terreno_{nome}_alternativo_{o:02d}',[(f'bloco_{o:02d}_alternativo',L[i],0,0)])
def moto(R):
    b,L,v=J.moto()
    for i,m in enumerate(L):
        if i in MOTO:art(R,'minigames',f'moto_{i:02d}_{MOTO[i]}',b,m,v)
def rodovia(R):
    for i,(V,F) in J.rodovia().items():est(R,'minigames',f'moto_cenario_{i:03d}',[('peca',V,F)],J.Tex(None),pitch=25)
def snowboard(R,k):
    prog,t,x,pp,tab,C=J.PISTAS[k];d=J.programa(prog);O=J.tmd(J.lzs(open(J.M+t,'rb').read()));tx=J.Tex(J.vram_tims(J.lzs(open(J.M+x,'rb').read())));us=set()
    for n,q in C.items():
        P=J.pista(d,O,pp,tab,q);est(R,'minigames','snowboard_'+n,P,tx,yaw=0,pitch=70)
        if len(q)>3:
            for p in P:est(R,'minigames',f'snowboard_{n}_{p[0]}',[p],tx,yaw=0,pitch=70)
        for g in q:us|=set(J.percurso(d,tab+32*g)[2].reshape(-1).tolist())
    for i,o in enumerate(O):
        if i not in us or i==0:est(R,'minigames',f'snowboard_{"ab"[k]}_objeto_{i:03d}',[('objeto',)+tuple(o[:2])],tx)
def corrida(R,n):
    P,v,(b,L),h=J.corrida(n);t=J.Tex(v.v)
    est(R,'minigames','chocobo_'+n,[p for p in P if p[0]!='distante'],t,yaw=20,pitch=50)
    est(R,'minigames',f'chocobo_{n}_ceu',[p for p in P if p[0]=='distante'],t,yaw=20,pitch=-10)   # separado: a cupula do ceu esconderia a pista
    for i,m in enumerate(L):art(R,'minigames',f'chocobo_{n[6:]}_{i:02d}'+('_'+CORR[i] if i in CORR else ''),b,m,v)
def montanha(R):
    P,O,v=J.montanha();t=J.Tex(v);est(R,'minigames','montanha_russa',P,t,yaw=0,pitch=60)
    for i,(V,F) in O.items():est(R,'minigames',f'montanha_russa_objeto_{i:02d}',[('objeto',V,F)],t,pitch=20)
def outros(R):
    t=J.Tex(None)
    for (V,F),n in zip(J.submarinos(),('amarelo','azul','vermelho_com_torpedos','vermelho')):est(R,'minigames','submarino_'+n,[('submarino',V,F)],t,yaw=35,pitch=25)
    est(R,'minigames','forte_condor_relevo',[('relevo',)+J.condor()],t,yaw=0,pitch=70)
def faz(a):
    global D
    D,f,arg=a;R=[]
    try:globals()[f](R,*arg);return R,None
    except Exception:return R,(f,arg,traceback.format_exc()[-700:])
def extras(saida,processos=4):
    """-> lista no formato de converter(): [(('ext',pasta,nome),informacoes)]"""
    for s in PASTAS:os.makedirs(f'{saida}/{s}',exist_ok=True);os.makedirs(f'{saida}/previas/{s}',exist_ok=True)
    A=[('modelos_do_mapa',()),('snowboard',(0,)),('snowboard',(1,)),('rodovia',()),('montanha',()),('corrida',('pista_curta',)),('corrida',('pista_longa',)),('moto',()),('outros',())]+[('terreno',(n,)) for n in W.MAPAS]
    for f in sorted(os.listdir(G.M)):
        n=f[:-4]
        if (n in INVOC and (n[:6]!='KNIGHT' or f[-3:]=='LZS')) and not(n in('KUJATA','ODIN1') and f[-3:]=='LZS'):A.append(('magia',(f,f'{n}_{INVOC[n]}','invocacoes')))
        elif n in MAGIA:A.append(('magia',(f,f'{n}_{MAGIA[n]}','magias')))
        if not(n[:6]=='KNIGHT' and n!='KNIGHTS') and n not in('WPBI','WPCU','WPEA','WPKE','WPSI'):A.append(('efeito',(f,)))   # cavaleiros: ja estao em invocacoes; WP*: armas ja extraidas
    with ProcessPoolExecutor(processos) as e:X=list(e.map(faz,[(saida,)+a for a in A]))
    er=[x[1] for x in X if x[1]];print('extras: erros',len(er));[print(*x) for x in er[:6]]
    Q=[];V=set();rep=0
    for s,n,r in (y for x in X for y in x[0]):
        h=hashlib.md5(rend.Doc(f'{saida}/{s}/{n}.glb').b).digest()
        if h in V:os.remove(f'{saida}/{s}/{n}.glb');os.remove(f'{saida}/previas/{s}/{n}.png');rep+=1;continue
        V.add(h);Q.append((('ext',s,n),r))
    print('extras:',dict(collections.Counter(j[1] for j,_ in Q)),'repetidos removidos',rep);return Q
if __name__=='__main__':extras(os.path.abspath(sys.argv[1]),4)
