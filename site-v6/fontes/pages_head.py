# ---------- INÍCIO ----------
im = INDEX_MAIN
im = im.replace('<h1 id="h1">', '<h1 id="h1" data-pal>').replace('<div class="hero-palco rv d3" id="heroPalco">', '<div class="hero-palco rv d3" id="heroPalco" data-cresce>')
im = im.replace('<div class="met">', '<div class="met" data-trocas>')
im = im.replace('<a class="btn btn-esc" href="#contacto">Pedir o StarMap <span class="s">→</span></a>', '<a class="btn btn-esc" href="starmap.html">Conhecer o StarMap <span class="s">→</span></a>')
im = im.replace('<p class="pre">Valor definido a partir do relatório do StarMap</p>', '<p class="pre">Valor definido a partir do relatório do StarMap</p>\n          <a class="btn btn-cla" href="starcadence.html">Ver o StarCadence <span class="s">→</span></a>')
im = im.replace('<p class="pre">Acompanhamento mensal · desde 49 €/mês</p>', '<p class="pre">Acompanhamento mensal · desde 49 €/mês</p>\n          <a class="btn btn-cla" href="starorbit.html">Ver o StarOrbit <span class="s">→</span></a>')
im = im.replace('<a class="btn btn-cla" href="#formulario">Pedir proposta visual</a>', '<a class="btn btn-cla" href="starprism.html">Conhecer o StarPrism</a>')
im = im.replace('<div class="trab-top rv"><h3>', '<div class="trab-top rv"><h3>').replace('<span class="sub">Cada um com identidade própria.</span></h3>', '<span class="sub">Cada um com identidade própria.</span></h3><a class="btn btn-cla" href="trabalhos.html">Ver todos os trabalhos <span class="s">→</span></a>')
im = im.replace('onsubmit="return enviar(event)"', 'data-form')
assert 'starmap.html' in im and 'trabalhos.html' in im and 'data-form' in im
page('index.html', 'Starmountain Flash · Para que a empresa cresça e a equipa respire', 'Através do método StarCadence, tiro das mãos da sua equipa todo o trabalho repetitivo.', 'index.html', im)

CARTA = im[im.index('<div class="carta">'):im.index('<div class="trab">')]
FORM = im[im.index('<form class="form"'):im.index('</form>') + 7]

def fecho_web(): return fecho('Veja o novo site <span class="sub">antes de decidir.</span>', 'A proposta visual é gratuita. Se gostar e quiser avançar, marcamos uma reunião online para alinhar os detalhes.', ('Pedir proposta visual', 'contacto.html#formulario'), ('Agendar reunião', 'contacto.html'))

