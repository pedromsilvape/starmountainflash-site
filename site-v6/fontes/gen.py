import json, base64, re, os
import pathlib
F = str(pathlib.Path(__file__).resolve().parent) + '/'
R = F
OUT = F + '../out/'
os.makedirs(OUT, exist_ok=True)
src = open(F + 'base.html').read()
CSS = src[src.index('<style>') + 7:src.index('</style>')] + open(F + 'extra.css').read() + open(F + 'extra2.css').read()
JS = open(F + 'common.js').read()
INDEX_MAIN = src[src.index('<!-- 0. HERO -->'):src.index('<footer>')]

imgs = json.load(open(F + 'imgs.json'))
B64 = lambda v: v if v.startswith('data:') else 'data:image/jpeg;base64,' + v
FOTO = 'data:image/webp;base64,' + base64.b64encode(open(F + 'foto.webp', 'rb').read()).decode()
META = [('ubi', 'dei.ubi.pt', 'UBI · Informática', 'Institucional'), ('planet', 'comunidadeplanet.pt', 'Planet Trading', 'Landing page'), ('studyos', 'gestaocrew.pt', 'StudyOS', 'Plataforma'), ('diogo', 'coachdiogocosta.pt', 'Diogo Costa', 'Website'), ('beatriz', 'personaltrainerbeatriznunes.pt', 'Beatriz Nunes', 'Website'), ('lgbt', 'lgbthealth.ubi.pt', 'UBI · LGBT Health', 'Institucional'), ('sara', 'sararmarques.pt', 'Sara Marques', 'Website')]
MINIS = ''.join(f'<div class="mini"><div class="mini-b"><i></i><i></i><i></i><span>{d}</span></div><img src="{B64(imgs[k])}" alt="{n}" loading="lazy"><div class="nm">{n}<em>{t}</em></div></div>' for k, d, n, t in META) * 2

M5 = '<i></i><i></i><i></i><i></i><i></i>'
def manchas(c): return f'<div class="manchas {c}">{M5}</div>'
SETA = '<span class="s">→</span>'

METODOS = [('starmap.html', 'StarMap', 'Diagnóstico: para onde vai o tempo da equipa', 'm-a'),
           ('starcadence.html', 'StarCadence', 'Automações construídas por etapas', 'm-b'),
           ('starorbit.html', 'StarOrbit', 'Acompanhamento mensal depois da entrega', 'm-c'),
           ('starprism.html', 'StarPrism', 'Websites, a começar por uma proposta visual gratuita', 'm-b')]

def nav(atual):
    ICM = {'starmap.html': 'busca', 'starcadence.html': 'ligar', 'starorbit.html': 'radar', 'starprism.html': 'ecra'}
    CURTO = {'starmap.html': 'Ver para onde vai o tempo', 'starcadence.html': 'Automações por etapas', 'starorbit.html': 'Acompanhamento mensal', 'starprism.html': 'Websites com proposta gratuita'}
    dd = ''.join(f'<a href="{h}"><span class="ic-dd">{ic(ICM[h])}</span><span><b>{n}</b><small>{CURTO[h]}</small></span></a>' for h, n, d, c in METODOS)
    dd += f'<a href="ferramentas.html"><span class="ic-dd">{ic("camadas")}</span><span><b>Ferramentas</b><small>Ligações às que já usa</small></span></a>'
    dd += f'<a href="contacto.html"><span class="ic-dd">{ic("cal")}</span><span><b>Proposta visual</b><small>Gratuita, antes de decidir</small></span></a>'
    at = lambda h: ' class="at"' if h == atual else ''
    met_at = ' at' if atual in [m[0] for m in METODOS] + ['ferramentas.html'] else ''
    emp_at = ' at' if atual in ['sobre.html', 'contacto.html'] else ''
    return f'''<div class="aviso" id="aviso"><b>NOVO</b><a href="starmap.html">StarMap<span class="av-l">: veja numa semana para onde vai o tempo da sua equipa</span> →</a><button class="fx" aria-label="Fechar aviso" onclick="this.parentNode.classList.add(&quot;fechado&quot;)">✕</button></div>
<nav class="nav" id="nav">
  <div class="wrap">
    __LOGO__
    <div class="nav-links">
      <div class="nav-dd{met_at}"><button type="button" aria-haspopup="true">Métodos <svg viewBox="0 0 10 10"><path d="M2 3.5l3 3 3-3"/></svg></button>
        <div class="dd">{dd}</div>
      </div>
      <a href="trabalhos.html"{at('trabalhos.html')}>Trabalhos</a>
      <div class="nav-dd emp{emp_at}"><button type="button" aria-haspopup="true">Empresa <svg viewBox="0 0 10 10"><path d="M2 3.5l3 3 3-3"/></svg></button>
        <div class="dd dd-peq"><a href="sobre.html"><span class="ic-dd">{ic('pessoa')}</span><span><b>Sobre</b><small>Quem está por trás</small></span></a><a href="contacto.html"><span class="ic-dd">{ic('chat')}</span><span><b>Contacto</b><small>Reunião, WhatsApp ou email</small></span></a><a href="index.html#perguntas"><span class="ic-dd">{ic('lista')}</span><span><b>Perguntas</b><small>Respostas às dúvidas comuns</small></span></a></div>
      </div>
      <a href="blog.html"{at('blog.html')}>Blog</a>
    </div>
    <div class="nav-dir"><a class="nav-lang" href="__LANG__" hreflang="__LANGC__">__LANGTXT__</a><a class="btn btn-esc nav-cta" href="contacto.html">Agendar reunião <svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a><button class="nav-menu" id="btnMenu">Menu</button></div>
  </div>
</nav>
<div class="painel" id="painel"><button id="fecharMenu">Fechar</button>
  <small>Métodos</small>{''.join(f'<a class="peq" href="{h}">{n}</a>' for h, n, d, c in METODOS)}<a class="peq" href="ferramentas.html">Ferramentas</a>
  <small>Empresa</small><a class="peq" href="trabalhos.html">Trabalhos</a><a class="peq" href="sobre.html">Sobre</a><a class="peq" href="blog.html">Blog</a><a class="peq" href="contacto.html">Contacto</a>
  <small>Idioma</small><a class="peq" href="__LANG__" hreflang="__LANGC__">__LANGN__</a>
</div>
'''

LOGO = open(F + 'logo/logo.html').read()
FAV = open(F + 'logo/fav.txt').read()
FOOTER = '''<footer>
  <div class="wrap">
    <div class="rod">
      <div class="marca">__LOGO__<p>Para que a empresa cresça e a equipa respire.</p>
        <div class="redes"><a href="https://www.linkedin.com/company/starmountain-flash" aria-label="LinkedIn"><svg viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/></svg></a><a href="https://www.instagram.com/starmountainflash/" aria-label="Instagram"><svg viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5v.01"/></svg></a><a href="https://wa.me/351937800553" aria-label="WhatsApp"><svg viewBox="0 0 24 24"><path d="M4 20l1.3-4A8 8 0 1 1 8 18.7z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.5-2-1-1 1a3.5 3.5 0 0 1-2-2l1-1-1-2z"/></svg></a><a href="mailto:geral@starmountainflash.pt" aria-label="Email"><svg viewBox="0 0 24 24"><path d="M4 6h16v12H4z"/><path d="M4 7l8 6 8-6"/></svg></a></div></div>
      <div><h4>Métodos</h4><ul><li><a href="starmap.html">StarMap</a></li><li><a href="starcadence.html">StarCadence</a></li><li><a href="starorbit.html">StarOrbit</a></li><li><a href="starprism.html">StarPrism</a></li></ul></div>
      <div><h4>Empresa</h4><ul><li><a href="sobre.html">Sobre</a></li><li><a href="trabalhos.html">Trabalhos</a></li><li><a href="contacto.html">Contacto</a></li></ul></div>
      <div><h4>Recursos</h4><ul><li><a href="blog.html">Blog</a></li><li><a href="ferramentas.html">Ferramentas</a></li><li><a href="index.html#perguntas">Perguntas</a></li></ul></div>
      <div><h4>Legal</h4><ul><li><a href="privacidade.html">Privacidade</a></li><li><a href="cookies.html">Cookies</a></li><li><a href="termos.html">Termos</a></li><li><a href="aviso-legal.html">Aviso legal</a></li><li><a href="https://www.livroreclamacoes.pt">Livro de Reclamações</a></li></ul></div>
    </div>
    <div class="legal"><span>© 2026 Starmountain Flash. Todos os direitos reservados.</span><span>Covilhã · Serra da Estrela · <a class="lang" href="__LANG__" lang="__LANGC__">__LANGN__</a></span></div>
  </div>
</footer>
'''

def fecho(titulo='Comece por saber <span class="sub">para onde vai o tempo.</span>', texto='Agende uma reunião de 30 minutos. Conversamos sobre a empresa e as tarefas que mais pesam à equipa, e sai a saber se o StarMap faz sentido para si.', b1=('Agendar reunião', 'contacto.html'), b2=('Pedir proposta visual de website', 'contacto.html#formulario')):
    return f'''<section class="fecho">
  <div class="fecho-caixa">{manchas('m-c')}
    <h2 class="rv">{titulo}</h2>
    <p class="rv d1">{texto}</p>
    <div class="fecho-ctas rv d2"><a class="btn btn-cla" href="{b1[1]}">{b1[0]} {SETA}</a><a class="btn btn-vidro" href="{b2[1]}">{b2[0]}</a></div>
  </div>
</section>
'''

def ph(chip, titulo, lead, ctas, palco='', meta=None, chip_tag='Método'):
    m = f'<div class="ph-meta rv d3">{"".join(f"<span>{x}</span>" for x in meta)}</div>' if meta else ''
    p = f'<div class="ph-palco rv d3" data-cresce>{palco}</div>' if palco else ''
    return f'''<header class="ph">
  <div class="ph-caixa{'' if palco else ' sem-palco'}">
    <div class="wrap ph-txt">
      <span class="ph-chip rv"><i>{chip_tag}</i>{chip}</span>
      <h1 data-pal>{titulo}</h1>
      <p class="lead rv d2">{lead}</p>
      <div class="hero-ctas rv d3">{ctas}</div>
      {m}
    </div>
    {p}
  </div>
</header>
'''

def fases(lista):
    out = ''
    for i, (q, t, d) in enumerate(lista, 1):
        out += f'<div class="fase rv"><span class="n">{i:02d}</span><div><span class="q">{q}</span><h3>{t}</h3></div><p>{d}</p></div>'
    return f'<div class="fases">{out}</div>'

IC = {
 'escudo': '<path d="M12 3l7 3v5c0 4.5-3 8.3-7 10-4-1.7-7-5.5-7-10V6l7-3z"/>',
 'relogio': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'pessoa': '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-7 8-7s8 3 8 7"/>',
 'lista': '<path d="M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01"/>',
 'grafico': '<path d="M5 19V9M12 19V5M19 19v-7"/>',
 'check': '<path d="M5 12l4 4 10-10"/>',
 'camadas': '<path d="M12 3l9 5-9 5-9-5 9-5z"/><path d="M3 13l9 5 9-5"/>',
 'ligar': '<circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.5 6H14a4 4 0 0 1 0 8h-4a4 4 0 0 0 0 8"/>',
 'teste': '<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.7 3h10.6A2 2 0 0 0 19 18l-5-9V3"/>',
 'chave': '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3"/>',
 'radar': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><path d="M12 12l6-6"/>',
 'ajuste': '<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
 'mail': '<path d="M4 6h16v12H4z"/><path d="M4 7l8 6 8-6"/>',
 'chat': '<path d="M4 5h16v11H9l-5 4z"/>',
 'cal': '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
 'ecra': '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
 'tel': '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11 18h2"/>',
 'busca': '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4-4"/>',
 'doc': '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
 'globo': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>',
 'pin': '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 'carro': '<circle cx="9" cy="20" r="1.5"/><circle cx="17" cy="20" r="1.5"/><path d="M3 4h2l2.5 12h11L21 8H6.5"/>',
 'chapeu': '<path d="M2 9l10-5 10 5-10 5-10-5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
 'medalha': '<circle cx="12" cy="15" r="5"/><path d="M8 3l4 7 4-7"/>',
}
def ic(n): return f'<svg viewBox="0 0 24 24">{IC[n]}</svg>'
def itens(lst): return '<div class="itens">' + ''.join(f'<div class="item rv d{(i % 3) + 1}"><span class="ic">{ic(a)}</span><h3>{b}</h3><p>{c}</p></div>' for i, (a, b, c) in enumerate(lst)) + '</div>'

def seguinte(excl):
    seg = [m for m in METODOS if m[0] != excl][:3]
    return '<div class="seguinte">' + ''.join(f'<a class="seg rv d{i+1}{" escuro" if c == "m-c" else ""}" href="{h}">{manchas(c)}<span class="vai">↗</span><small>Método</small><h3>{n}</h3><p>{d}</p></a>' for i, (h, n, d, c) in enumerate(seg)) + '</div>'

def faq(lst): return '<div class="faq rv d1">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in lst) + '</div>'

BOOK = 'https://calendar.app.google/vBDqjrrLaz3TtPJ86'
def liga_marcacao(html):
    import re
    def troca(m):
        a = m.group(0)
        if 'Agendar reunião' not in a: return a
        a = re.sub(r'href="[^"]*"', f'href="{BOOK}"', a, count=1)
        if 'target=' not in a: a = a.replace('<a ', '<a target="_blank" rel="noopener" ', 1)
        return a
    return re.sub(r'<a [^>]*>(?:(?!</a>).)*</a>', troca, html, flags=re.S)

# landing pages de anúncios: só o logo em cima (sem ligação) e rodapé mínimo com os links legais
LP_NAV = '<header class="nav lp-top" id="nav"><div class="wrap">__LOGO_LP__</div></header>'
LP_FOOTER = '<footer class="lp-ft"><div class="wrap"><span>© 2026 Starmountain Flash</span><div><a href="privacidade.html">Privacidade</a><a href="cookies.html">Cookies</a><a href="termos.html">Termos</a><a href="aviso-legal.html">Aviso legal</a><a href="https://www.livroreclamacoes.pt" target="_blank" rel="noopener">Livro de Reclamações</a></div></div></footer>'

import re as _re0
_re_lp = _re0.compile(r'<a href="[^"]*" class="logo"[^>]*?((?: aria-label="[^"]*")?>.*)</a>$', _re0.S)
def page(fname, title, desc, atual, body, head='', lp=False):
    html = f'''<!DOCTYPE html>
<html lang="pt-PT">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<link rel="icon" type="image/svg+xml" href="{FAV}">
<meta name="description" content="{desc}">
{head}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,300;6..72,400;6..72,500&family=Geist:wght@300;400;500;600&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
{LP_NAV if lp else nav(atual)}
{body}
{LP_FOOTER if lp else FOOTER}
<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js"></script>
<script>{JS}</script>
</body>
</html>'''
    html = html.replace('__LOGO_LP__', _re_lp.sub(r'<div class="logo"\1</div>', LOGO, 1)).replace('__LOGO__', LOGO).replace('__MINIS__', MINIS).replace('__FOTO__', FOTO)
    html = liga_marcacao(html)
    open(OUT + fname, 'w').write(html)

exec(open(F + 'pages_head.py').read() + open(F + 'pages_sub.py').read() + open(F + 'pages_v5.py').read() + open(F + 'pages_lp.py').read() + open(F + 'pages_en.py').read())
print(sorted(os.listdir(OUT)))
