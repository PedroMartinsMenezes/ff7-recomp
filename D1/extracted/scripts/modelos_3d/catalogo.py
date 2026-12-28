import os,html,collections,glob
import visualizar
def catalogo(D,Q,dup,n_proc=4):
    red,grande=visualizar.visualizar(D,n_proc)
    I=collections.defaultdict(dict)
    for j,r in Q:
        k=j[0];sub,n=(j[2],j[3]) if k=='bat' else ('cenarios_de_batalha',j[2]) if k=='sta' else (j[1],j[2])  # 'cam' e 'ext'
        if not r['tri']:continue
        t=f"{r['tri']} triângulos"
        if r.get('anims'):t+=f" · {r['anims']} animações"
        if r.get('malhas',0)>1:t+=f" · {r['malhas']} peças"
        if r.get('sem_textura'):t+=f" · {r['sem_textura']} triângulos sem textura no disco"
        if k=='cam' and j[4][0]=='bsx':
            c=sorted({a for a,_ in j[5]});t+=' · cenários: '+', '.join(c[:6])+(f' e mais {len(c)-6}' if len(c)>6 else '')
        I[sub][n]=t
    for f in glob.glob(D+'/armas/*.glb'):I['armas'][os.path.basename(f)[:-4]]=''
    T=[('personagens_batalha','Personagens em batalha'),('armas','Armas'),('inimigos','Inimigos'),('cenarios_de_batalha','Cenários de batalha'),('personagens_campo','Personagens principais nos cenários'),('personagens_secundarios','Demais personagens nos cenários'),('objetos_de_campo','Objetos, criaturas e outros modelos dos cenários'),
       ('invocacoes','Invocações'),('magias','Personagens das magias'),('efeitos_de_magias','Peças dos efeitos de magias e golpes'),('mapa_mundi','Mapa-múndi'),('minigames','Minigames')]
    o=['''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Modelos 3D – Final Fantasy VII (PSX), Disco 1</title><style>
body{font:15px system-ui,sans-serif;margin:0;background:#20262e;color:#e8ebef}header{position:sticky;top:0;background:#2a323c;padding:12px 20px;display:flex;gap:16px;align-items:center;flex-wrap:wrap}h1{font-size:18px;margin:0}input{font:inherit;padding:6px 10px;border-radius:6px;border:1px solid #56606d;background:#1a1f26;color:inherit;min-width:240px}
main{padding:0 20px 40px}summary{font-size:17px;font-weight:600;padding:14px 0;cursor:pointer}.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:12px}.c{background:#2a323c;border-radius:8px;overflow:hidden;font-size:13px;display:flex;flex-direction:column}.c:hover,.c:focus-within{outline:2px solid #6db3ff}a{color:inherit;text-decoration:none}.v,.b{flex:1}.d{padding:7px 10px;border-top:1px solid #3a4450;color:#9fcbff}.d:hover,.d:focus{text-decoration:underline}#m{color:#ffb4a8}img{width:100%;aspect-ratio:1;display:block;background:#5a6473}b{display:block;padding:8px 10px 2px;overflow-wrap:anywhere}small{display:block;padding:0 10px 10px;color:#aeb7c2}</style>
<header><h1>Modelos 3D – Final Fantasy VII, Disco 1</h1><input id="q" type="search" placeholder="Buscar por nome ou cenário" aria-label="Buscar"><span>Clique em um modelo para abri-lo em 3D (precisa de internet).</span><span id="m" role="status"></span></header><main>''']
    nota=lambda s,n:' · em 3D: {} das {} animações'.format(*red[f'{s}/{n}']) if f'{s}/{n}' in red else ' · grande demais para o visualizador' if f'{s}/{n}' in grande else ''
    abre=lambda s,n:('b','download') if f'{s}/{n}' in grande else ('v','title="Ver em 3D no Babylon.js Sandbox"')
    for s,t in T:
        d=I[s];assert len(d)==len(glob.glob(f'{D}/{s}/*.glb')),(s,len(d));print(s,len(d))
        o.append(f'<details{" open" if s=="personagens_batalha" else ""}><summary>{t} ({len(d)})</summary><div class="g">'+''.join(f'<div class="c"><a class="{abre(s,n)[0]}" href="{s}/{n}.glb" {abre(s,n)[1]}><img loading="lazy" alt="" src="previas/{s}/{n}.png"><b>{html.escape(n)}</b><small>{html.escape(d[n])}{nota(s,n)}</small></a><a class="d" href="{s}/{n}.glb" download>Baixar GLB</a></div>' for n in sorted(d))+'</div></details>')
        for n in d:assert os.path.exists(f'{D}/previas/{s}/{n}.png'),n
    o.append('''</main><script>const D=[...document.querySelectorAll('details')],o=D.map(d=>d.open);q.oninput=()=>{const v=q.value.trim().toLowerCase();D.forEach((d,i)=>{let n=0;d.querySelectorAll('.c').forEach(a=>{const s=!v||a.textContent.toLowerCase().includes(v);a.hidden=!s;a.style.display=s?'':'none';n+=s});d.style.display=n?'':'none';d.open=v?n>0:o[i]})}
// abre o modelo na sandbox: ele vai no proprio endereco, depois do '#', e por isso nao e enviado ao servidor
// DATA e BASE64 em maiusculas de proposito: em minusculas a sandbox nao carrega as texturas
let recebe;window.modelo=b=>recebe(b);
const ler=u=>new Promise((ok,no)=>{const s=document.createElement('script');recebe=ok;s.onload=()=>s.remove();s.onerror=()=>{s.remove();no(Error('arquivo não encontrado: '+u))};s.src=u;document.head.append(s)});
const base64=b=>new Promise((ok,no)=>{const r=new FileReader;r.onload=()=>ok(r.result.split(',')[1]);r.onerror=()=>no(r.error);r.readAsDataURL(b)});
let ocupado=false;
document.querySelector('main').addEventListener('click',async e=>{const a=e.target.closest('.v');if(!a||e.ctrlKey||e.metaKey||e.shiftKey)return;e.preventDefault();if(ocupado)return;ocupado=true;m.textContent='';
const w=window.open('about:blank','_blank');
try{if(!w)throw Error('o navegador bloqueou a nova aba');
const h=a.getAttribute('href'),z=Uint8Array.from(atob(await ler('visualizar/'+h.replace(/glb$/,'js'))),c=>c.charCodeAt(0)),g=await new Response(new Blob([z]).stream().pipeThrough(new DecompressionStream('gzip'))).blob();
w.opener=null;w.location.href='https://sandbox.babylonjs.com/#?assetUrl=DATA:;BASE64,'+(await base64(g)).replace(/=+$/,'')+',/'+h.split('/').pop()}
catch(x){if(w)w.close();m.textContent='Não foi possível abrir: '+x.message}finally{ocupado=false}})</script></html>''')
    open(D+'/catalogo.html','w',encoding='utf-8').write('\n'.join(o));print(len(dup),sorted(dup.items())[:6],collections.Counter(dup.values()).most_common(8))
