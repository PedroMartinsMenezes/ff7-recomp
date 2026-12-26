import os,html,collections,glob
def catalogo(D,Q,dup):
    I=collections.defaultdict(dict)
    for j,r in Q:
        k=j[0];sub,n=(j[2],j[3]) if k=='bat' else ('cenarios_de_batalha',j[2]) if k=='sta' else (j[1],j[2])
        if not r['tri']:continue
        t=f"{r['tri']} triângulos"
        if r.get('anims'):t+=f" · {r['anims']} animações"
        if k=='cam' and j[4][0]=='bsx':
            c=sorted({a for a,_ in j[5]});t+=' · cenários: '+', '.join(c[:6])+(f' e mais {len(c)-6}' if len(c)>6 else '')
        I[sub][n]=t
    for f in glob.glob(D+'/armas/*.glb'):I['armas'][os.path.basename(f)[:-4]]=''
    T=[('personagens_batalha','Personagens em batalha'),('armas','Armas'),('inimigos','Inimigos'),('cenarios_de_batalha','Cenários de batalha'),('personagens_campo','Personagens principais nos cenários'),('personagens_secundarios','Demais personagens nos cenários'),('objetos_de_campo','Objetos, criaturas e outros modelos dos cenários')]
    o=['''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Modelos 3D – Final Fantasy VII (PSX), Disco 1</title><style>
body{font:15px system-ui,sans-serif;margin:0;background:#20262e;color:#e8ebef}header{position:sticky;top:0;background:#2a323c;padding:12px 20px;display:flex;gap:16px;align-items:center;flex-wrap:wrap}h1{font-size:18px;margin:0}input{font:inherit;padding:6px 10px;border-radius:6px;border:1px solid #56606d;background:#1a1f26;color:inherit;min-width:240px}
main{padding:0 20px 40px}summary{font-size:17px;font-weight:600;padding:14px 0;cursor:pointer}.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:12px}a{color:inherit;text-decoration:none;background:#2a323c;border-radius:8px;overflow:hidden;font-size:13px}a:hover,a:focus{outline:2px solid #6db3ff}img{width:100%;aspect-ratio:1;display:block;background:#5a6473}b{display:block;padding:8px 10px 2px;overflow-wrap:anywhere}small{display:block;padding:0 10px 10px;color:#aeb7c2}</style>
<header><h1>Modelos 3D – Final Fantasy VII, Disco 1</h1><input id="q" type="search" placeholder="Buscar por nome ou cenário" aria-label="Buscar"></header><main>''']
    for s,t in T:
        d=I[s];assert len(d)==len(glob.glob(f'{D}/{s}/*.glb')),(s,len(d));print(s,len(d))
        o.append(f'<details{" open" if s=="personagens_batalha" else ""}><summary>{t} ({len(d)})</summary><div class="g">'+''.join(f'<a href="{s}/{n}.glb"><img loading="lazy" alt="" src="previas/{s}/{n}.png"><b>{html.escape(n)}</b><small>{html.escape(d[n])}</small></a>' for n in sorted(d))+'</div></details>')
        for n in d:assert os.path.exists(f'{D}/previas/{s}/{n}.png'),n
    o.append('''</main><script>const D=[...document.querySelectorAll('details')],o=D.map(d=>d.open);q.oninput=()=>{const v=q.value.trim().toLowerCase();D.forEach((d,i)=>{let n=0;d.querySelectorAll('a').forEach(a=>{const s=!v||a.textContent.toLowerCase().includes(v);a.hidden=!s;a.style.display=s?'':'none';n+=s});d.style.display=n?'':'none';d.open=v?n>0:o[i]})}</script></html>''')
    open(D+'/catalogo.html','w',encoding='utf-8').write('\n'.join(o));print(len(dup),sorted(dup.items())[:6],collections.Counter(dup.values()).most_common(8))
