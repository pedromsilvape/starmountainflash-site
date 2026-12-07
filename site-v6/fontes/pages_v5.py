# ===== páginas convertidas do v5 (artigos do blog) =====
# Lê o conteúdo de fontes/v5/ (cópia das páginas antigas) e volta a montá-lo no design v6.
# Cada página gerada fica registada em ROTAS_V5 (ficheiro -> endereço) para o prod.py.
import re as _re, json as _json, html as _html
V5 = F + 'v5/'
ROTAS_V5 = {}

def _entre(h, a, b, ini=0):
    i = h.index(a, ini) + len(a)
    return h[i:h.index(b, i)]

def _head_v5(h, en=False):
    """JSON-LD e hreflang da página antiga (o resto do <head> é refeito pelo prod.py)."""
    hd = h[:h.index('</head>')]
    partes = _re.findall(r'<script type="application/ld\+json">.*?</script>', hd, _re.S)
    partes += _re.findall(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', hd)
    partes += _re.findall(r'<meta name="robots" content="[^"]*">', hd)
    return '\n'.join(partes)

def _meta_desc(h):
    return _re.search(r'<meta name="description" content="([^"]*)"', h).group(1)

def _titulo(h):
    return _re.search(r'<title>(.*?)</title>', h, _re.S).group(1).strip()

def _tabelas(html):
    """Cada <td> recebe o nome da coluna (data-l), para no telemóvel a tabela passar a cartões sem scroll."""
    def uma(m):
        t = m.group(0)
        cab = [_re.sub(r'<[^>]+>', '', x).strip() for x in _re.findall(r'<th[^>]*>(.*?)</th>', t, _re.S)]
        def linha(r):
            k = [0]
            def cel(c):
                i = k[0]; k[0] += 1
                lab = _html.escape(cab[i]) if i < len(cab) else ''
                return f'<td data-l="{lab}"' + c.group(1)
            return _re.sub(r'<td(\s|>)', cel, r.group(0))
        t = _re.sub(r'<tr>.*?</tr>', linha, t, flags=_re.S)
        return f'<div class="tabela">{t}</div>'
    return _re.sub(r'<table>.*?</table>', uma, html, flags=_re.S)

def _ctas(html, href='contacto.html#formulario'):
    def uma(m):
        a = m.group(0)
        ey = _re.search(r'<span class="ey">(.*?)</span>', a, _re.S)
        t = _re.search(r'<p class="t">(.*?)</p>', a, _re.S)
        p = _re.search(r'<p class="p">(.*?)</p>', a, _re.S)
        bt = _re.search(r'<(button|a)\s([^>]*)>(.*?)</(?:button|a)>', a, _re.S)
        lab = (bt.group(3) if bt else 'Falar comigo').replace('↗', '').strip()
        alvo = href
        if bt and bt.group(1) == 'a':
            alvo = _re.search(r'href="([^"]*)"', bt.group(2)).group(1)
            alvo = {'/avaliacoes-google': 'starprism.html', '/websites': 'starprism.html', '/automacoes': 'starcadence.html'}.get(alvo, alvo)
        return (f'<aside class="acta"><span class="acta-ey">{ey.group(1) if ey else ""}</span>'
                f'<p class="acta-t">{t.group(1) if t else ""}</p><p class="acta-p">{p.group(1) if p else ""}</p>'
                f'<a class="btn btn-esc" href="{alvo}">{lab} {SETA}</a></aside>')
    return _re.sub(r'<aside class="bcta[^"]*">.*?</aside>', uma, html, flags=_re.S)

def _faq(h):
    if 'id="faq"' not in h: return []
    sec = _entre(h, 'id="faq"', '</section>')
    return [(q.strip(), a.strip()) for q, a in _re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>', sec, _re.S)]

MESES = {'janeiro': 'jan.', 'fevereiro': 'fev.', 'março': 'mar.', 'abril': 'abr.', 'maio': 'mai.', 'junho': 'jun.', 'julho': 'jul.', 'agosto': 'ago.', 'setembro': 'set.', 'outubro': 'out.', 'novembro': 'nov.', 'dezembro': 'dez.'}
def _curta(d):
    m = _re.match(r'(\d+) de (\w+) de (\d{4})', d)
    return f'{m.group(1)} {MESES.get(m.group(2), m.group(2))} {m.group(3)}' if m else d

def toc(links, titulo='Neste artigo'):
    if not links: return ''
    ls = ''.join(f'<a href="#{i}">{t}</a>' for i, t in links)
    return f'<aside class="ac-toc"><details open><summary>{titulo}</summary><nav>{ls}</nav></details></aside>'

def cartao_art(r, i=0):
    iso, d, cat, t, u, a, c = r
    return f'<a class="bg-c rv d{(i % 3) + 1}" href="{BU}{u}"><div class="img">{manchas(c)}<svg class="art" viewBox="0 0 200 120">{ART_SVG[a]}</svg></div><div class="tx"><span class="meta"><span>{CAL}<time datetime="{iso}">{d}</time></span><span>{TAGI}{cat}</span></span><h3>{t}</h3><span class="ler">Ler mais ›</span></div></a>'

# artigos que existem mas não aparecem na listagem (decisão pendente sobre preços)
ART_EXTRA = {'quanto-custa-automacao-ia-empresa': ('barras', 'm-b'), 'quanto-custa-um-site-pme-portugal': ('janela', 'm-c')}
POR_SLUG = {r[4]: r for r in ART}

def artigo(slug):
    h = open(V5 + f'blog/{slug}/index.html').read()
    hero = _entre(h, 'id="hero"', '</section>')
    cat = _re.sub(r'<[^>]+>', '', _entre(hero, '<span class="mono eb" data-hi>', '</span>')).strip()
    titulo = _re.sub(r'<[^>]+>', '', _entre(hero, '<h1', '</h1>').split('>', 1)[1]).strip()
    pm = _re.findall(r'<span>(.*?)</span>', _entre(hero, '<div class="pmeta" data-hi>', '</div>'))
    data, leitura = pm[0], (pm[1] if len(pm) > 1 else '')
    lead = _entre(hero, '<p class="lead" data-hi>', '</p>')
    links = _re.findall(r'<a href="#([^"]+)">(?:<span>\d+</span>)?(.*?)</a>', _entre(hero, '<nav class="tc2', '</nav>')) if 'tc2' in hero else []
    corpo = _entre(h, '<article class="prose">', '</article>')
    corpo = _tabelas(_ctas(corpo))
    if slug in POR_SLUG:
        iso, _, _, _, _, a, c = POR_SLUG[slug]
    else:
        a, c = ART_EXTRA.get(slug, ('docs', 'm-a'))
        iso = (_re.search(r'"datePublished":\s*"([^"]+)"', h) or _re.search(r'()', '')).group(1)[:10]
    if not links:
        links = _re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', corpo)
    body = f'''<header class="ah"><div class="wrap">
  <a class="voltar rv" href="blog.html">‹ Voltar ao blog</a>
  <div class="ah-meta rv d1"><span>{TAGI}{cat}</span><span>{CAL}<time datetime="{iso}">{data}</time></span>{f"<span>{leitura}</span>" if leitura else ""}</div>
  <h1 data-pal>{titulo}</h1>
  <p class="lead rv d2">{lead}</p>
  <div class="ah-img rv d3">{manchas(c)}<svg class="art" viewBox="0 0 200 120">{ART_SVG[a]}</svg></div>
</div></header>
<section class="ac"><div class="wrap ac-g">{toc(links)}<article class="prose">{corpo}</article></div></section>
'''
    fq = _faq(h)
    if fq: body += faq2('Perguntas <span class="sub">sobre este tema.</span>', fq)
    mesma = [r for r in ART if r[4] != slug and r[2] == cat]
    outras = [r for r in ART if r[4] != slug and r[2] != cat]
    rel = (mesma + outras)[:3]
    body += f'''<section class="sec sec-rel"><div class="wrap"><p class="etq rv">{ic('lista')}Continuar a ler</p><h2 class="h2 rv d1">Artigos <span class="sub">relacionados.</span></h2>
  <div class="bg bg-rel">{''.join(cartao_art(r, i) for i, r in enumerate(rel))}</div></div></section>
'''
    body += fc_web() if cat == 'Websites' else fc()
    fname = f'blog--{slug}.html'
    page(fname, _titulo(h), _meta_desc(h), 'blog.html', body, _head_v5(h))
    ROTAS_V5[fname] = f'/blog/{slug}'

import os as _os
for _s in sorted(_os.listdir(V5 + 'blog')):
    artigo(_s)

open(OUT + 'rotas-v5.json', 'w').write(_json.dumps(ROTAS_V5, indent=1, ensure_ascii=False))
