"""Site v6 (design Aveno): passa as páginas geradas em site-v6/out/ para public/.

Uso:  python3 site-v6/fontes/gen.py && python3 site-v6/prod.py

- CSS e JS saem para ficheiros com hash em public/assets/v6/ (cache longa).
- Imagens embutidas (base64) passam a ficheiros em public/assets/v6/img/.
- Fontes próprias (Newsreader, Geist, Geist Mono), sem Google Fonts.
- Ligações .html passam a endereços limpos (/starmap, /blog/pagina-2, ...).
- Junta o aviso de cookies e a medição do site v5 (vendor/medicao.js).
"""
import base64, hashlib, json, pathlib, re, shutil

AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parent
F = AQUI / 'fontes'
OUT = AQUI / 'out'
PUB = RAIZ / 'public'
ASSETS = PUB / 'assets' / 'v6'
URL = 'https://starmountainflash.pt'

# página gerada -> endereço público
ROTAS = {
    'index.html': '/', 'starmap.html': '/starmap', 'starcadence.html': '/starcadence',
    'starorbit.html': '/starorbit', 'starprism.html': '/starprism', 'ferramentas.html': '/ferramentas',
    'trabalhos.html': '/trabalhos', 'sobre.html': '/sobre', 'contacto.html': '/contacto',
    'blog.html': '/blog', 'blog-2.html': '/blog/pagina-2', 'blog-3.html': '/blog/pagina-3',
    'reuniao.html': '/reuniao', '404.html': '/404',
}
# páginas convertidas do v5 (artigos, casos, legais, ...), registadas pelo gerador
if (OUT / 'rotas-v5.json').exists():
    ROTAS.update(json.loads((OUT / 'rotas-v5.json').read_text()))
# pasta em public/ de cada endereço
PASTA = {r: ('inicio' if r == '/' else r.strip('/')) for r in ROTAS.values()}


def h(dados: bytes) -> str:
    return hashlib.sha1(dados).hexdigest()[:12]


def escreve_asset(dados: bytes, ext: str, sub: str = '') -> str:
    pasta = ASSETS / sub if sub else ASSETS
    pasta.mkdir(parents=True, exist_ok=True)
    nome = f'{h(dados)}.{ext}'
    (pasta / nome).write_bytes(dados)
    return f'/assets/v6/{sub + "/" if sub else ""}{nome}'


def fontes_css() -> str:
    defs = [('Newsreader', 'newsreader-latin-300-normal', 300, 'normal'), ('Newsreader', 'newsreader-latin-400-normal', 400, 'normal'),
            ('Newsreader', 'newsreader-latin-400-italic', 400, 'italic'), ('Newsreader', 'newsreader-latin-500-normal', 500, 'normal'),
            ('Geist', 'geist-sans-latin-300-normal', 300, 'normal'), ('Geist', 'geist-sans-latin-400-normal', 400, 'normal'),
            ('Geist', 'geist-sans-latin-500-normal', 500, 'normal'), ('Geist', 'geist-sans-latin-600-normal', 600, 'normal'),
            ('Geist Mono', 'geist-mono-latin-400-normal', 400, 'normal'), ('Geist Mono', 'geist-mono-latin-500-normal', 500, 'normal')]
    css, pre = [], []
    for fam, fich, peso, est in defs:
        url = escreve_asset((F / 'fonts' / f'{fich}.woff2').read_bytes(), 'woff2', 'fonts')
        css.append(f"@font-face{{font-family:'{fam}';font-style:{est};font-weight:{peso};font-display:swap;src:url({url}) format('woff2')}}")
        if fich in ('newsreader-latin-400-normal', 'geist-sans-latin-400-normal', 'geist-sans-latin-500-normal'):
            pre.append(url)
    return '\n'.join(css), pre


JSONLD = {
    '@context': 'https://schema.org',
    '@type': 'ProfessionalService',
    '@id': URL + '/#negocio',
    'name': 'Starmountain Flash',
    'url': URL,
    'logo': URL + '/img/logo-starmountain-flash.png',
    'image': URL + '/img/og-starmountain-flash.jpg',
    'email': 'geral@starmountainflash.pt',
    'telephone': '+351937800553',
    'address': {'@type': 'PostalAddress', 'addressLocality': 'Covilhã', 'addressCountry': 'PT'},
    'areaServed': {'@type': 'Country', 'name': 'Portugal'},
    'founder': {'@type': 'Person', 'name': 'Pedro Pereira'},
    'description': 'Através do método StarCadence, tiro das mãos da sua equipa todo o trabalho repetitivo. Para que a empresa cresça e a equipa respire.',
    'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Métodos', 'itemListElement': [
        {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': 'StarMap', 'url': URL + '/starmap', 'description': 'Diagnóstico de uma semana: para onde vai o tempo da equipa e o que automatizar primeiro.'}},
        {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': 'StarCadence', 'url': URL + '/starcadence', 'description': 'Automações construídas por etapas a partir do relatório do StarMap.'}},
        {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': 'StarOrbit', 'url': URL + '/starorbit', 'description': 'Acompanhamento mensal de automações e websites.'}},
        {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': 'StarPrism', 'url': URL + '/starprism', 'description': 'Websites, a começar por uma proposta visual gratuita.'}},
    ]},
}


def escreve_404(html, css_url, js_url):
    """A 404 é servida pelo not-found do Next: guarda o corpo da página v6 num módulo TypeScript."""
    corpo = html[html.index('<body>') + 6:html.rindex('</body>')]
    corpo = re.sub(r'<script src="/assets/v6/[^"]+" defer></script>', '', corpo).strip()
    ts = ('// Gerado por site-v6/prod.py a partir da página 404 do site v6. Não editar à mão.\n'
          f'export const CSS = {json.dumps(css_url)};\nexport const JS = {json.dumps(js_url)};\n'
          f'export const CORPO = {json.dumps(corpo, ensure_ascii=False)};\n')
    (RAIZ / 'src' / 'lib' / 'pagina404.ts').write_text(ts)


def main():
    if ASSETS.exists():
        shutil.rmtree(ASSETS)
    ASSETS.mkdir(parents=True)
    ff_css, preload = fontes_css()
    css_url = js_url = None
    paginas = {}

    for nome, rota in ROTAS.items():
        html = (OUT / nome).read_text()

        # CSS partilhado -> ficheiro
        a, b = html.index('<style>'), html.index('</style>')
        css = html[a + 7:b]
        html = html[:a] + '__CSS__' + html[b + 8:]
        # JS partilhado (último <script> inline) -> ficheiro, com a Lenis e a medição
        sj = html.rindex('<script>'); ej = html.index('</script>', sj)
        js = html[sj + 8:ej]
        html = html[:sj] + '__JS__' + html[ej + 9:]
        html = re.sub(r'<script src="https://cdn\.jsdelivr\.net/npm/lenis[^"]*"></script>\s*', '', html)
        # Google Fonts fora
        html = re.sub(r'<link rel="preconnect" href="https://fonts\.(googleapis|gstatic)\.com"[^>]*>\s*', '', html)
        html = re.sub(r'<link href="https://fonts\.googleapis\.com[^"]*" rel="stylesheet">\s*', '', html)

        # imagens embutidas -> ficheiros
        def img(m):
            mime, dados = m.group(1), base64.b64decode(m.group(2))
            ext = {'image/webp': 'webp', 'image/jpeg': 'jpg', 'image/png': 'png', 'image/svg+xml': 'svg'}[mime]
            return escreve_asset(dados, ext, 'img')
        html = re.sub(r'data:(image/(?:webp|jpeg|png|svg\+xml));base64,([A-Za-z0-9+/=]+)', img, html)
        css = re.sub(r'data:(image/(?:webp|jpeg|png));base64,([A-Za-z0-9+/=]+)', img, css)

        if css_url is None:
            css_url = escreve_asset((ff_css + '\n' + css).encode(), 'css')
            lenis = (F / 'vendor' / 'lenis.min.js').read_text()
            medicao = (F / 'vendor' / 'medicao.js').read_text()
            js_url = escreve_asset((lenis + ';\n' + medicao + ';\n' + js).encode(), 'js')

        # ligações limpas
        def liga(m):
            alvo, ancora = m.group(2), m.group(3) or ''
            return f'{m.group(1)}"{ROTAS.get(alvo, "/" + alvo[:-5]) if alvo != "index.html" else "/"}{ancora}"'
        html = re.sub(r'(href=)"([a-z0-9\-]+\.html)(#[^"]*)?"', liga, html)
        html = html.replace('href="/#', 'href="/#')
        html = html.replace('https://starmountainflash.pt/blog/', '/blog/')
        html = re.sub(r'href="404"', 'href="/"', html)
        en = rota == '/en' or rota.startswith('/en/')
        if en:  # ligações internas de uma página inglesa vão para a versão inglesa, quando existe
            rotas = set(ROTAS.values())
            html = re.sub(r'href="(/(?!en\b|assets/|api/)[^"#?]*)([#?][^"]*)?"', lambda m: f'href="/en{m.group(1).rstrip("/") if m.group(1) != "/" else ""}{m.group(2) or ""}"' if ('/en' + (m.group(1) if m.group(1) != '/' else '')).rstrip('/') in rotas or m.group(1) == '/' else m.group(0), html)
        # par PT/EN (hreflang e ligação de idioma no rodapé)
        pt_r = (rota[3:] or '/') if en else rota
        en_r = '/en' + ('' if rota == '/' else rota) if not en else rota
        tem_en = en_r in set(ROTAS.values())
        html = html.replace('__LANG__', (pt_r if en else (en_r if tem_en else '/en'))).replace('__LANGC__', 'pt' if en else 'en').replace('__LANGN__', 'Português' if en else 'English').replace('__LANGTXT__', 'PT / <b>EN</b>' if en else '<b>PT</b> / EN')

        # <head>: estilos, fontes, SEO, ícones, Plausible
        canon = URL + ('/' if rota == '/' else rota)
        titulo = re.search(r'<title>(.*?)</title>', html).group(1)
        desc = re.search(r'<meta name="description" content="([^"]*)"', html).group(1)
        cab = [
            '<meta name="theme-color" content="#FFFFFF">',
            f'<link rel="canonical" href="{canon}">',
            '<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">',
            '<link rel="icon" href="/favicon.ico" sizes="any">',
            '<link rel="apple-touch-icon" href="/apple-touch-icon.png">',
            '<meta property="og:type" content="website">', '<meta property="og:locale" content="pt_PT">',
            '<meta property="og:site_name" content="Starmountain Flash">',
            f'<meta property="og:title" content="{titulo}">', f'<meta property="og:description" content="{desc}">',
            f'<meta property="og:url" content="{canon}">',
            f'<meta property="og:image" content="{URL}/img/og-starmountain-flash.jpg">',
            '<meta name="twitter:card" content="summary_large_image">',
            f'<link rel="alternate" type="text/plain" title="llms.txt" href="{URL}/llms.txt">',
        ]
        cab += [f'<link rel="preload" href="{u}" as="font" type="font/woff2" crossorigin>' for u in preload]
        cab.append(f'<link rel="stylesheet" href="{css_url}">')
        if rota in ('/', '/en'):
            cab.append('<script type="application/ld+json">' + json.dumps(JSONLD, ensure_ascii=False) + '</script>')
        cab.append('<script async src="https://plausible.io/js/pa-2lRVurfYSTx4d-6iro9y0.js"></script>')
        cab.append('<script>window.plausible=window.plausible||function(){(plausible.q=plausible.q||[]).push(arguments)},plausible.init=plausible.init||function(i){plausible.o=i||{}};plausible.init()</script>')
        if re.match(r'^(/en)?/blog/(?!pagina-)', rota):
            cab = [c.replace('content="website"', 'content="article"') for c in cab]
        if en:
            cab = [c.replace('content="pt_PT"', 'content="en_GB"') for c in cab]
        if tem_en and 'hreflang=' not in html:
            cab += [f'<link rel="alternate" hreflang="pt-PT" href="{URL}{pt_r if pt_r != "/" else "/"}">', f'<link rel="alternate" hreflang="en" href="{URL}{en_r}">', f'<link rel="alternate" hreflang="x-default" href="{URL}{pt_r if pt_r != "/" else "/"}">']
        cab = [c for c in cab if not (('name="robots"' in c and 'name="robots"' in html) or ('og:locale' in c and 'og:locale' in html))]
        html = html.replace('__CSS__', '\n'.join(cab))
        html = html.replace('__JS__', f'<script src="{js_url}" defer></script>')

        if rota == '/404':
            escreve_404(html, css_url, js_url)
            continue
        destino = PUB / PASTA[rota] / 'index.html'
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(html)
        paginas[rota] = str(destino.relative_to(RAIZ))
    print(json.dumps(paginas, indent=1, ensure_ascii=False))
    print('css', css_url, 'js', js_url)


if __name__ == '__main__':
    main()
