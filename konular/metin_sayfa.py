"""Dizi metnini (konular/*-metinler.md) telefonda okunan sayfaya çevirir. python konular/metin_sayfa.py <metin.md> <index.html> (index.html'in başı korunur)"""
import re, html, sys
s = open(sys.argv[1], encoding='utf-8').read(); e = html.escape; H = open(sys.argv[2], encoding='utf-8').read()
g, k = s.split('## Kaynaklar'); o = []; nav = []; acik = 0
for p in g.split('\n\n')[3:]:
    p = p.strip()
    if not p: continue
    if p.startswith('### '):
        if acik: o.append('</section>')
        acik = 1; no, ad = p[4:].split('. ', 1); nav.append((no, ad)); o.append(f'<section id="b{no}"><h3><span>{no}. bölüm</span>{e(ad)}</h3>')
    elif p.startswith('## '):
        if acik: o.append('</section>')
        acik = 0; o.append(f'<h2>{e(p[3:])}</h2>')
    elif p.startswith('**'): o.append(f'<p class="acilis">{e(p.strip("*"))}</p><p class="kart">Furkan · {no}. bölüm · {e(ad)}</p>')
    elif p.startswith('*Tilavet'): o.append(f'<p class="tilavet"><b>Tilavet</b>{e(p.strip("*")[9:])}</p>')
    elif p.startswith('*Merak:*'): o.append(f'<p class="merak">{e(p[9:])}</p>')
    elif p.startswith('*Görüntü:*'): a, b = p[10:].strip()[2:].split('.** ', 1); o.append(f'<p class="gor"><b>{e(a)}</b>{e(b)}</p>')
    else: o.append(f'<p>{e(p)}</p>')
o.append('</section>')
sat = [[c.strip() for c in x.strip('|').split('|')] for x in k.split('\n') if re.match(r'\| \d', x)]
kay = ''.join(f'<li><b>{e(a)}</b><br>{e(b)}{"<br><i>" + e(c) + "</i>" if c else ""}</li>' for a, b, c in sat)
ic = [x for x in k.split('\n\n') if x.strip() and not x.strip().startswith('|')]
yeni = f'<nav><ol>{"".join(f"<li><a href=#b{a}>{a}. {e(b)}</a></li>" for a, b in nav)}</ol></nav>{"".join(o)}<h2>Kaynaklar</h2>{"".join(f"<p>{e(x.strip())}</p>" for x in ic)}<ul class="kay">{kay}</ul></main></body></html>'
open(sys.argv[2], 'w', encoding='utf-8').write(H[:H.index('<nav>')].replace('3. taslak', '4. taslak') + yeni); print(len(nav), len(sat))
