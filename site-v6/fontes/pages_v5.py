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
# chamadas próprias de alguns artigos (posição -> eyebrow, título, texto, botão, destino)
CTA_ART = {
    ('como-implementar-ia-pme', False): {
        'meio': ('Primeiro trimestre', 'Já sabes que tarefa ocupa mais horas à tua equipa?', 'Se não sabes o número, é por aí que começa o StarMap.', 'Conhecer o StarMap', 'starmap.html'),
        'fim': ('StarMap', 'Antes de automatizar, vê para onde vai o tempo.', 'Uma semana de registo e um relatório com o que vale a pena automatizar primeiro, e porquê.', 'Conhecer o StarMap', 'starmap.html')},
    ('como-implementar-ia-pme', True): {
        'meio': ('First quarter', 'Do you know which task takes the most hours from your team?', 'If you don\'t know the number, that is where StarMap starts.', 'Discover StarMap', '/en/starmap'),
        'fim': ('StarMap', 'Before you automate, see where the time goes.', 'One week of logging and a report on what is worth automating first, and why.', 'Discover StarMap', '/en/starmap')},
    ('automatizar-encomendas-pdf-ia', False): {
        'meio': ('Encomendas', 'Quantas encomendas copia a tua equipa à mão por semana?', 'Se não sabes o número, é por aí que começa o StarMap.', 'Conhecer o StarMap', 'starmap.html'),
        'fim': ('StarMap', 'Antes de automatizar as encomendas, vê para onde vai o tempo.', 'Uma semana de registo e um relatório com o que vale a pena automatizar primeiro, e porquê.', 'Conhecer o StarMap', 'starmap.html')},
    ('automatizar-encomendas-pdf-ia', True): {
        'meio': ('Orders', 'How many orders does your team retype by hand every week?', 'If you don\'t know the number, that is where StarMap starts.', 'Discover StarMap', '/en/starmap'),
        'fim': ('StarMap', 'Before you automate orders, see where the time goes.', 'One week of logging and a report on what is worth automating first, and why.', 'Discover StarMap', '/en/starmap')},
    ('email-empresa-ia', False): {
        'meio': ('Email da empresa', 'Quantas horas passa a tua equipa a responder ao mesmo email?', 'Descobre numa semana, com o StarMap, onde está o trabalho repetido.', 'Conhecer o StarMap', 'starmap.html'),
        'fim': ('StarMap', 'Antes de automatizar o email, vê para onde vai o tempo.', 'Uma semana de registo e um relatório com o que vale a pena automatizar primeiro, e porquê.', 'Conhecer o StarMap', 'starmap.html')},
    ('email-empresa-ia', True): {
        'meio': ('Company email', 'How many hours does your team spend answering the same email?', 'Find out in one week, with StarMap, where the repeated work is.', 'Discover StarMap', '/en/starmap'),
        'fim': ('StarMap', 'Before you automate email, see where the time goes.', 'One week of logging and a report on what is worth automating first, and why.', 'Discover StarMap', '/en/starmap')},
}

def artigo(slug, en=False):
    L = 'en/' if en else ''
    h = open(V5 + f'{L}blog/{slug}/index.html').read()
    hero = _entre(h, 'id="hero"', '</section>')
    cat = _re.sub(r'<[^>]+>', '', _entre(hero, '<span class="mono eb" data-hi>', '</span>')).strip()
    cat_ver = cat
    cat = {'Automation': 'Automação', 'SEO and AI': 'SEO and AI'.replace('SEO and AI', 'SEO e IA')}.get(cat, cat)
    titulo = _re.sub(r'<[^>]+>', '', _entre(hero, '<h1', '</h1>').split('>', 1)[1]).strip()
    pm = _re.findall(r'<span>(.*?)</span>', _entre(hero, '<div class="pmeta" data-hi>', '</div>'))
    data, leitura = pm[0], (pm[1] if len(pm) > 1 else '')
    lead = _entre(hero, '<p class="lead" data-hi>', '</p>')
    links = _re.findall(r'<a href="#([^"]+)">(?:<span>\d+</span>)?(.*?)</a>', _entre(hero, '<nav class="tc2', '</nav>')) if 'tc2' in hero else []
    corpo = _entre(h, '<article class="prose">', '</article>')
    for pos, (ey, t, pp, lab, alvo) in CTA_ART.get((slug, en), {}).items():
        corpo = _re.sub(rf'<aside class="bcta {pos}">.*?</aside>', lambda m: f'<aside class="bcta {pos}"><span class="ey">{ey}</span><p class="t">{t}</p><p class="p">{pp}</p><a href="{alvo}">{lab}</a></aside>', corpo, flags=_re.S)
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
  <div class="ah-meta rv d1"><span>{TAGI}{cat_ver}</span><span>{CAL}<time datetime="{iso}">{data}</time></span>{f"<span>{leitura}</span>" if leitura else ""}</div>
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
    fname = f'{"en--" if en else ""}blog--{slug}.html'
    page(fname, _titulo(h), _meta_desc(h), 'blog.html', body, _head_v5(h))
    ROTAS_V5[fname] = f'{"/en" if en else ""}/blog/{slug}'
    return fname

import os as _os
for _s in sorted(_os.listdir(V5 + 'blog')):
    artigo(_s)

open(OUT + 'rotas-v5.json', 'w').write(_json.dumps(ROTAS_V5, indent=1, ensure_ascii=False))

# ---------- casos de estudo (/trabalhos/<slug>) ----------
def _prefixa(html):
    """Classes do v5 passam a c-*, para não colidirem com o CSS do v6."""
    html = _re.sub(r'\s(data-split|data-cards|data-ramp|data-hi)(="[^"]*")?', '', html)
    html = _re.sub(r'style="margin-top:3rem"', '', html)
    return _re.sub(r'class="([^"]*)"', lambda m: 'class="' + ' '.join('c-' + c for c in m.group(1).split()) + '"', html)

SETA_EXT = '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M7 17 17 7M8 7h9v9"/></svg>'
def caso(slug, en=False):
    h = open(V5 + f'{"en/" if en else ""}trabalhos/{slug}/index.html').read()
    hero = _entre(h, 'id="hero"', '</section>')
    h1 = _entre(hero, '<h1', '</h1>').split('>', 1)[1]
    if '<br>' in h1:
        a, b = h1.split('<br>', 1); h1 = f'{a} <span class="sub">{b}</span>'
    lead = _entre(hero, '<p class="lead" data-hi>', '</p>')
    ext = _re.search(r'<a href="([^"]+)" class="u"[^>]*>(.*?)</a>', hero)
    shot = _re.search(r'<div class="shot"[^>]*><img class="on" src="([^"]+)"', hero).group(1)
    url_txt = _re.sub(r'<[^>]+>', '', _entre(hero, '<span class="on">', '</span>'))
    nome = _re.search(r'<span>([^<]+)</span></nav>', hero).group(1)
    resto = h[h.index('</section>', h.index('id="hero"')) + 10:h.index('<div id="cwrap"')]
    resto = resto.replace('<a class="pill d"', '<a class="btn btn-cla"').replace('↗', '').replace('href="/trabalhos/', 'href="/trabalhos/')
    resto = _prefixa(resto)
    resto = resto.replace('class="c-btn c-btn-cla"', 'class="btn btn-cla"')
    resto = _re.sub(r'<section class="c-sec c-tight"><a class="c-nextw"', '<section class="c-sec c-fim"><a class="c-nextw"', resto)
    ctas = ''
    if ext:
        ctas += f'<a class="btn btn-esc" href="{ext.group(1)}" target="_blank" rel="noopener">{"See" if en else "Ver"} {ext.group(2).replace("↗", "").strip()} {SETA_EXT}</a>'
    ctas += '<a class="btn btn-cla" href="contacto.html#formulario">Pedir proposta visual</a>'
    body = f'''<header class="ch"><div class="wrap">
  <a class="voltar rv" href="trabalhos.html">‹ Todos os trabalhos</a>
  <span class="ph-chip rv d1"><i>Caso</i>{nome}</span>
  <h1 data-pal>{h1}</h1>
  <p class="lead rv d2">{lead}</p>
  <div class="hero-ctas rv d3">{ctas}</div>
</div>
<div class="wrap"><div class="ch-palco rv d3">{manchas('m-b')}<div class="ui cx ch-br"><div class="mini-b"><i></i><i></i><i></i><span>{url_txt}</span></div><img src="{shot}" alt="{nome}" loading="eager"></div></div></div></header>
<div class="cs">{resto}</div>
'''
    body += fc_web()
    fname = f'{"en--" if en else ""}trabalhos--{slug}.html'
    page(fname, _titulo(h), _meta_desc(h), 'trabalhos.html', body, _head_v5(h))
    ROTAS_V5[fname] = f'{"/en" if en else ""}/trabalhos/{slug}'
    return fname

for _s in ['ubi', 'planet-trading', 'studyos', 'beatriz-nunes']:
    caso(_s)
open(OUT + 'rotas-v5.json', 'w').write(_json.dumps(ROTAS_V5, indent=1, ensure_ascii=False))

# ---------- páginas legais ----------
def legal(slug, en=False):
    h = open(V5 + f'{"en/" if en else ""}{slug}/index.html').read()
    hero = _entre(h, 'id="hero"', '</section>')
    h1 = _entre(hero, '<h1', '</h1>').split('>', 1)[1]
    if '<br>' in h1:
        a, b = h1.split('<br>', 1); h1 = f'{a} <span class="sub">{b}</span>'
    data = _re.sub(r'<[^>]+>', '', _entre(hero, '<div class="pmeta" data-hi>', '</div>'))
    lead = _entre(hero, '<p class="lead" data-hi>', '</p>')
    links = _re.findall(r'<a href="#([^"]+)">(?:<span>\d+</span>)?(.*?)</a>', _entre(hero, '<nav class="tc2', '</nav>'))
    corpo = _entre(h, '<article class="prose legal">', '</article>')
    corpo = _re.sub(r'\s+', ' ', corpo)
    corpo = corpo.replace('<div class="lother"><span class="ey">', '<aside class="acta lother"><span class="acta-ey">').replace('</a></div></div>', '</a></div></aside>')
    corpo = _tabelas(corpo)
    body = f'''<header class="ah"><div class="wrap">
  <span class="ph-chip rv"><i>Legal</i>{data}</span>
  <h1 data-pal>{h1}</h1>
  <p class="lead rv d2">{lead}</p>
</div></header>
<section class="ac"><div class="wrap ac-g">{toc(links, 'Nesta página')}<article class="prose legal">{corpo}</article></div></section>
'''
    fname = f'{"en--" if en else ""}legal--{slug}.html'
    page(fname, _titulo(h), _meta_desc(h), '', body, _head_v5(h))
    ROTAS_V5[fname] = f'{"/en" if en else ""}/{slug}'
    return fname

for _s in ['privacidade', 'cookies', 'termos', 'aviso-legal']:
    legal(_s)

# ---------- análise gratuita (página de anúncio) ----------
OK = '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
def form_analise(i):
    return f'''<form class="ag-form ui" id="{i}" data-go="/analise-gratuita/obrigado" novalidate>
  <p class="ag-form-t">Peça a sua análise gratuita</p>
  <div class="campos">
    <input name="website" type="text" required placeholder="Link do seu site (www.suaempresa.pt)" inputmode="url" autocomplete="url">
    <input name="nome" required placeholder="Nome" autocomplete="name">
    <input name="email" type="email" required placeholder="Email" autocomplete="email">
  </div>
  <button type="submit" class="btn btn-esc">Quero a minha análise gratuita {SETA}</button>
  <p class="ag-nota">Sem custo e sem compromisso. Os dados servem só para preparar e enviar a análise. <a href="privacidade.html" target="_blank" rel="noopener">Privacidade</a>.</p>
</form>'''

def _ag():
    h = open(V5 + 'analise-gratuita/index.html').read()
    lst = lambda xs: ''.join(f'<li>{OK}<span>{x}</span></li>' for x in xs)
    body = f'''<section class="hero ag-hero"><div class="hero-caixa ag-caixa">{manchas('m-c')}
  <div class="ag-g">
    <div class="ag-tx">
      <span class="ph-chip rv"><i>Gratuita</i>Análise ao seu site · Sem compromisso</span>
      <h1 data-pal>Descubra onde o seu site <span class="sub">está a perder clientes.</span></h1>
      <p class="lead rv d2">Envie o link do seu site e receba, em até 3 dias úteis, um relatório em PDF com o que deve corrigir primeiro.</p>
      <ul class="ag-lista rv d3">{lst(['Os 3 problemas que mais afastam clientes, assinalados no seu site', 'Nota de 0 a 10 em cinco áreas, com os números explicados', 'A correção de cada problema e o que pode resolver sozinho'])}</ul>
      <p class="ag-av rv d3">Avaliações reais de clientes no <a href="https://www.trustpilot.com/review/starmountainflash.pt" target="_blank" rel="noopener">Trustpilot</a> e no <a href="https://www.google.com/search?kgmid=/g/11nvdc1v3n" target="_blank" rel="noopener">Google</a></p>
    </div>
    <div class="ag-fw rv d2" id="pedido">{form_analise('f1')}</div>
  </div>
</div></section>
<section class="sec"><div class="wrap">
  <p class="etq rv">{ic('lista')}Sinais de alerta</p><h2 class="h2 rv d1">Reconhece algum destes? <span class="sub">Então vale a pena pedir a análise.</span></h2>
  <div class="ag-3">
    <div class="ag-c rv d1"><span class="ag-n">01</span><h3>Tem visitas, mas poucos contactos</h3><p>As pessoas entram no site e saem sem ligar, escrever ou pedir orçamento.</p></div>
    <div class="ag-c rv d2"><span class="ag-n">02</span><h3>Não aparece no Google</h3><p>Quem procura o seu serviço na sua zona encontra primeiro a concorrência.</p></div>
    <div class="ag-c rv d3"><span class="ag-n">03</span><h3>No telemóvel custa a usar</h3><p>O site demora a abrir ou obriga a fazer zoom para ler e encontrar o contacto.</p></div>
  </div>
</div></section>
<section class="sec"><div class="wrap">
  <p class="etq rv">{ic('lista')}O que recebe</p><h2 class="h2 rv d1">Um relatório em PDF, <span class="sub">preparado para o seu site.</span></h2>
  <p class="lead ag-lead rv d2">Cada afirmação é verificada no seu site e o relatório é revisto por mim antes de seguir.</p>
  <div class="ag-4">
    <div class="ag-c rv d1"><span class="ag-n">01</span><h3>Nota por área</h3><p>Uma nota global e cinco notas parciais, para saber onde o site está forte e onde falha.</p><ul>{lst(['Mensagem e primeira impressão', 'Contacto e conversão', 'Telemóvel e velocidade', 'Confiança e prova', 'Visibilidade no Google'])}</ul></div>
    <div class="ag-c rv d2"><span class="ag-n">02</span><h3>Onde perde clientes</h3><p>Os três problemas com mais impacto, mostrados em capturas do seu próprio site.</p><ul>{lst(['Marcações feitas à mão', 'Análise na versão telemóvel', 'Começa pelo que já funciona'])}</ul></div>
    <div class="ag-c rv d1"><span class="ag-n">03</span><h3>Números explicados</h3><p>Os valores técnicos são traduzidos, para os perceber sem ser da área.</p><ul>{lst(['Velocidade medida no PageSpeed', 'Comparação com dois concorrentes', 'Antes e depois do título'])}</ul></div>
    <div class="ag-c rv d2"><span class="ag-n">04</span><h3>Como resolver</h3><p>A correção para cada problema, com o esforço que cada uma exige.</p><ul>{lst(['O que pode fazer já, sozinho', 'O que precisa de um profissional', 'Sem obrigação de contratar'])}</ul></div>
  </div>
  <div class="ag-cta rv"><a class="btn btn-esc" href="#pedido">Quero a minha análise gratuita ↑</a><small>Gratuita. Recebe o relatório em até 3 dias úteis.</small></div>
</div></section>
<section class="sec"><div class="wrap">
  <p class="etq rv">{ic('lista')}Como funciona</p><h2 class="h2 rv d1">Três passos. <span class="sub">Menos de um minuto do seu tempo.</span></h2>
  {fases([('Passo 1', 'Envie o link', 'Nome, email e site. Preencha o formulário. É tudo o que preciso para começar.'), ('Passo 2', 'Eu analiso', 'Vejo o seu site no telemóvel. Meço a velocidade, comparo com dois concorrentes locais e escolho os três problemas que mais clientes lhe estão a custar.'), ('Passo 3', 'Recebe o PDF', 'Em até 3 dias úteis. Chega ao seu email. Depois decide: corrige sozinho, pede-me ajuda ou não faz nada.')])}
</div></section>
<section class="sec"><div class="wrap">
  <p class="etq rv">{ic('lista')}Clientes</p><h2 class="h2 rv d1">O que dizem <span class="sub">os clientes.</span></h2>
  <div class="ag-3">
    <figure class="ag-c ag-rev rv d1"><span class="ag-est">★★★★★ <em>Trustpilot</em></span><h3>Recomendo vivamente</h3><blockquote>“Impecavelmente bem feito o trabalho, sem falhas, com melhoramentos ao que se pede e se torna necessário. Recomendo vivamente! Profissional de excelência!”</blockquote><figcaption><i>JR</i><span><b>João Rebordão</b>Avaliação no Trustpilot</span></figcaption></figure>
    <figure class="ag-c ag-rev rv d2"><span class="ag-est">★★★★★ <em>Trustpilot</em></span><h3>Excelente experiência do início ao fim!</h3><blockquote>“Fiquei muito satisfeito com o serviço da Star Mountain Flash. Todo o processo foi simples, rápido e profissional, desde o primeiro contacto até à conclusão do serviço.”</blockquote><figcaption><i>HP</i><span><b>Henrique Pereira</b>Avaliação no Trustpilot</span></figcaption></figure>
    <figure class="ag-c ag-rev rv d3"><span class="ag-est">★★★★★ <em>Google</em></span><blockquote>“Uma experiência muito positiva com a Starmountain Flash. Destaco o profissionalismo, a simpatia e a qualidade do serviço prestado. Recomendo!”</blockquote><figcaption><i>DB</i><span><b>Débora Baêta</b>Avaliação no Google</span></figcaption></figure>
  </div>
</div></section>
'''
    body += faq2('Antes de <span class="sub">pedir a análise.</span>', _faq(h))
    body += f'''<section class="fc"><div class="wrap"><div class="fc-caixa ag-fim rv">
  <div class="fc-txt"><h2>O seu site está a trabalhar para si? <span class="sub">Descubra em 3 dias úteis.</span></h2>
  <ul class="ag-lista">{lst(['Gratuita e sem compromisso', 'Preparada para o seu site e revista por mim', 'Relatório em PDF no seu email'])}</ul></div>
  <div class="ag-fw">{form_analise('f2')}</div>
</div></div></section>
'''
    page('analise-gratuita.html', _titulo(h), _meta_desc(h), '', body, _head_v5(h))
    ROTAS_V5['analise-gratuita.html'] = '/analise-gratuita'

    h = open(V5 + 'analise-gratuita/obrigado/index.html').read()
    passos = [('01', 'Vejo o seu site no telemóvel e meço a velocidade'), ('02', 'Comparo-o com dois concorrentes locais'), ('03', 'Envio-lhe o relatório, revisto por mim')]
    body = f'''<section class="hero"><div class="hero-caixa ag-ok">{manchas('m-c')}<div class="ag-ok-tx">
  <span class="ag-okc rv">{OK}</span>
  <span class="ph-chip rv d1"><i>Recebido</i>Pedido de análise</span>
  <h1 data-pal>Obrigado. <span class="sub">A sua análise já está na minha lista.</span></h1>
  <p class="lead rv d2">Recebe o relatório em PDF no seu email em até 3 dias úteis.</p>
  <ol class="ag-passos rv d3">{''.join(f'<li><span>{n}</span>{t}</li>' for n, t in passos)}</ol>
  <p class="ag-nota rv d3">Se não o vir na caixa de entrada, confirme a pasta de spam.</p>
  <div class="hero-ctas rv d3"><a class="btn btn-cla" href="index.html">Conhecer a Starmountain Flash {SETA}</a></div>
</div></div></section>
'''
    page('analise-obrigado.html', _titulo(h), _meta_desc(h), '', body, _head_v5(h))
    ROTAS_V5['analise-obrigado.html'] = '/analise-gratuita/obrigado'
_ag()
open(OUT + 'rotas-v5.json', 'w').write(_json.dumps(ROTAS_V5, indent=1, ensure_ascii=False))

# ---------- 404 (servida pelo not-found do Next, em PT ou EN conforme o endereço) ----------
_atalhos = [('starmap.html', 'StarMap', 'Para onde vai o tempo da equipa.', 'Where your team\'s time goes.'),
            ('starcadence.html', 'StarCadence', 'Automações construídas por etapas.', 'Automations built in stages.'),
            ('starprism.html', 'StarPrism', 'Websites, a começar por uma proposta visual gratuita.', 'Websites, starting with a free visual proposal.'),
            ('blog.html', 'Blog', 'Guias sobre automação, websites e visibilidade.', 'Guides on automation, websites and visibility.')]
_cards = ''.join(f'<a class="e4-c rv d{i % 3 + 1}" href="{u}"><b>{t}</b><span data-pt="{pt}" data-en="{en}">{pt}</span><em>›</em></a>' for i, (u, t, pt, en) in enumerate(_atalhos))
body = f'''<section class="hero"><div class="hero-caixa erro e4">
  <div><b>404</b>
  <h1 class="serif" data-pt="Esta página não existe." data-en="This page doesn't exist.">Esta página não existe.</h1>
  <p class="lead" data-pt="O endereço pode estar mal escrito ou a página pode ter mudado de sítio. Estes são os caminhos mais usados." data-en="The address may be mistyped or the page may have moved. These are the most visited places.">O endereço pode estar mal escrito ou a página pode ter mudado de sítio. Estes são os caminhos mais usados.</p>
  <div class="hero-ctas"><a class="btn btn-esc" href="index.html" data-pt="Página inicial" data-en="Home page">Página inicial</a><a class="btn btn-cla" href="contacto.html" data-pt="Falar comigo" data-en="Contact me">Falar comigo</a></div></div>
</div></section>
<section class="sec e4-sec"><div class="wrap"><div class="e4-g">{_cards}</div></div></section>
'''
page('404.html', 'Página não encontrada · Starmountain Flash', 'Esta página não existe.', '', body, '<meta name="robots" content="noindex, follow">')
