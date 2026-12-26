"""Torna as secoes colapsaveis.  Uso interno: secoes.py ARQUIVO.md"""
import sys,re
p=sys.argv[1]; t=open(p,encoding='utf-8').read()
assert '<details' not in t
parts=re.split(r'^## (.+)\n',t,flags=re.M)
o=[parts[0].rstrip()+'\n\nClique no título de uma seção para abri-la ou fechá-la.\n']
for h,b in zip(parts[1::2],parts[2::2]):
    b=b.strip(); intro=h=='Como ler' or h.startswith('Resumo')
    if intro: s=f'<b>{h}</b>'; a=' open'
    else:
        d,b=b.split('\n',1); b=b.strip()
        q=len(re.findall(r'^\| `',b,flags=re.M))
        s=f'<b>{h}</b> – {d.rstrip(".")} ({q:,} arquivo{"s" if q!=1 else ""})'.replace(',','.') if ',' not in d else f'<b>{h}</b> – {d.rstrip(".")} ('+f'{q:,}'.replace(',','.')+' arquivos)'
        a=f' id="{h.lower()}"'
    o.append(f'<details{a}>\n<summary>{s}</summary>\n\n{b}\n\n</details>\n')
open(p,'w',encoding='utf-8').write('\n'.join(o))
