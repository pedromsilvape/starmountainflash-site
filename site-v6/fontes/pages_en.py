# ===== versão inglesa (/en) =====
# As páginas principais saem da versão portuguesa já gerada, traduzidas com en_map.py.
# Artigos, casos e legais partem dos textos ingleses do v5 e passam pelos mesmos modelos.
exec(open(F + 'en_map.py').read())
NUCLEO = ['index.html', 'starmap.html', 'starcadence.html', 'starorbit.html', 'starprism.html', 'ferramentas.html',
          'trabalhos.html', 'sobre.html', 'contacto.html', 'blog.html', 'blog-2.html', 'blog-3.html']
FRASES = [('Artigos <span class="sub">relacionados.</span>', 'Related <span class="sub">articles.</span>'),
          ('Perguntas <span class="sub">sobre este tema.</span>', 'Questions <span class="sub">about this topic.</span>'),
          ('Antes de <span class="sub">pedir a análise.</span>', 'Before <span class="sub">requesting the review.</span>'),
          ('O que dizem <span class="sub">os clientes.</span>', 'What clients <span class="sub">say.</span>'),
          ('data-go="/analise-gratuita/obrigado"', 'data-go="/en/analise-gratuita/obrigado"')]
FALTA = {}

def traduz(html, nome=''):
    guard = []
    def tira(m): guard.append(m.group(0)); return f'\x01{len(guard) - 1}\x02'
    html = _re.sub(r'<(style|script)\b.*?</\1>', tira, html, flags=_re.S)
    html = _re.sub(r'<svg\b.*?</svg>', tira, html, flags=_re.S)
    for a, b in FRASES: html = html.replace(a, b)
    def data(s):
        return _re.sub(r'\b(\d{1,2}) (jan\.|fev\.|mar\.|abr\.|mai\.|jun\.|jul\.|ago\.|set\.|out\.|nov\.|dez\.) (\d{4})', lambda m: f'{m.group(1)} {MESES[m.group(2)]} {m.group(3)}', s)
    def txt(m):
        t = m.group(1); s = t.strip()
        if not s: return m.group(0)
        if s in T: return t.replace(s, T[s])
        if _re.search('[ãõçáéíóúâêôà]|\\b(de|da|do|para|que|não|com|os|as)\\b', s): FALTA.setdefault(s, nome)
        return data(t)
    html = _re.sub(r'(?<=[>\x02])([^<>\x01\x02]+)(?=[<\x01])', txt, html)
    def att(m):
        v = m.group(3)
        return f'{m.group(1)}={m.group(2)}{T.get(v.strip(), v)}{m.group(2)}'
    html = _re.sub(r'\b(alt|placeholder|aria-label|title|content)=(")([^"]*)"', att, html)
    html = html.replace('<html lang="pt-PT">', '<html lang="en">')
    html = _re.sub(r'href="([a-z0-9\-]+\.html)', lambda m: f'href="en--{m.group(1)}"' if _os.path.exists(OUT + 'en--' + m.group(1)) or m.group(1) in NUCLEO else m.group(0), html)
    html = _re.sub(r'<title>(.*?)</title>', lambda m: f'<title>{T.get(m.group(1), m.group(1))}</title>', html)
    return _re.sub(r'\x01(\d+)\x02', lambda m: guard[int(m.group(1))], html)

def traduz_ficheiro(fname):
    p = OUT + fname
    novo = traduz(open(p).read(), fname)
    open(p, 'w').write(novo)

# artigos, casos, legais (texto inglês do v5, modelo v6)
for _s in sorted(_os.listdir(V5 + 'en/blog')):
    if _os.path.isdir(V5 + 'en/blog/' + _s): artigo(_s, True)
for _s in ['ubi', 'planet-trading', 'studyos', 'beatriz-nunes']: caso(_s, True)
for _s in ['privacidade', 'cookies', 'termos', 'aviso-legal']: legal(_s, True)
# análise gratuita e 404: mesmos modelos, traduzidos
import shutil as _sh
for a, b, r in [('analise-gratuita.html', 'en--analise-gratuita.html', '/en/analise-gratuita'), ('analise-obrigado.html', 'en--analise-obrigado.html', '/en/analise-gratuita/obrigado')]:
    _sh.copyfile(OUT + a, OUT + b); ROTAS_V5[b] = r
# páginas principais
for n in NUCLEO:
    _sh.copyfile(OUT + n, OUT + 'en--' + n)
for f in sorted(_os.listdir(OUT)):
    if f.startswith('en--') and f.endswith('.html'): traduz_ficheiro(f)
for n in NUCLEO: ROTAS_V5['en--' + n] = {'index.html': '/en', 'blog-2.html': '/en/blog/pagina-2', 'blog-3.html': '/en/blog/pagina-3'}.get(n, '/en/' + n[:-5])
open(OUT + 'rotas-v5.json', 'w').write(_json.dumps(ROTAS_V5, indent=1, ensure_ascii=False))
open(OUT + 'falta-en.json', 'w').write(_json.dumps(FALTA, indent=0, ensure_ascii=False))
print('EN por traduzir:', len(FALTA))
