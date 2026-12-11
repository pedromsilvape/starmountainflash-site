# ===== landing page dos anúncios de automação: reunião gratuita de 30 minutos =====
# Sem menu (só o logo), uma só ação (marcar no calendário) e rodapé mínimo.
def _lp_auto():
    marcar = lambda txt='Marcar a reunião gratuita', cls='btn-esc': f'<a class="btn {cls} lp-marcar" href="{BOOK}" target="_blank" rel="noopener">{txt} {SETA}</a>'
    from urllib.parse import quote as _q
    WA = 'https://wa.me/351937800553?text=' + _q('Olá Pedro, vi a página da reunião gratuita mas nenhum horário me dá jeito. Podemos combinar outro?')
    alt = f'<p class="lp-alt">Nenhum horário lhe dá jeito? <a class="lp-wa" href="{WA}" target="_blank" rel="noopener">Envie mensagem por WhatsApp</a> e combinamos outro.</p>'
    nota = '<p class="lp-nota rv d3">Online, 30 minutos. Escolhe o dia e a hora no calendário.</p>' + alt.replace('class="lp-alt"', 'class="lp-alt rv d3"')
    ok = '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
    lst = lambda xs: ''.join(f'<li>{ok}<span>{x}</span></li>' for x in xs)
    body = ph('Reunião gratuita · 30 minutos',
              'Quantas horas perde a sua equipa <span class="sub">em tarefas repetidas?</span>',
              'Numa conversa de 30 minutos olhamos para a sua empresa e para as tarefas que mais pesam à equipa. Sai a saber o que faz sentido automatizar e por onde começar. Sem custo e sem compromisso.',
              marcar() + nota, DASH, chip_tag='Gratuita')
    body += f'''<section class="sec"><div class="wrap">
  <p class="etq rv">{ic('lista')}Reconhece isto?</p><h2 class="h2 rv d1">Tarefas pequenas, <span class="sub">mas que ocupam a semana.</span></h2>
  <div class="ag-3">
    <div class="ag-c rv d1"><span class="ag-n">01</span><h3>O mesmo dado em vários sítios</h3><p>O mesmo dado no programa, no Excel e no email, passado à mão de um lado para o outro.</p></div>
    <div class="ag-c rv d2"><span class="ag-n">02</span><h3>Sempre a mesma resposta</h3><p>Pedidos de informação e confirmações que têm quase sempre a mesma resposta, escrita de novo todas as vezes.</p></div>
    <div class="ag-c rv d3"><span class="ag-n">03</span><h3>Só uma pessoa sabe fazer</h3><p>Processos que param quando alguém falta ou sai, porque estão na cabeça de uma só pessoa.</p></div>
  </div>
</div></section>
<section class="sec"><div class="wrap">
  <p class="etq rv">{ic('lista')}Como funciona</p><h2 class="h2 rv d1">Três passos. <span class="sub">Meia hora do seu tempo.</span></h2>
  {fases([('Passo 1', 'Marca a hora', 'Escolhe no calendário o dia e a hora que dão jeito. A reunião é online.'), ('Passo 2', 'Conversamos 30 minutos', 'Fala-me da empresa, da equipa e das tarefas que se repetem. Faço as perguntas certas para perceber onde vai o tempo.'), ('Passo 3', 'Sai com um próximo passo', 'Fica a saber o que vale a pena automatizar, o que não vale, e se o StarMap faz sentido para a sua empresa. A decisão é sempre sua.')])}
</div></section>
<section class="sec"><div class="wrap">
  <p class="etq rv">{ic('lista')}Depois da reunião</p><h2 class="h2 rv d1">Primeiro mede-se. <span class="sub">Depois automatiza-se o que compensa.</span></h2>
  <div class="ag-3">
    <div class="ag-c rv d1"><span class="ag-n">StarMap</span><h3>Diagnóstico de uma semana</h3><p>A equipa regista as tarefas numa plataforma própria durante cinco dias úteis. No fim recebe um relatório com o que vale a pena automatizar primeiro, e porquê.</p></div>
    <div class="ag-c rv d2"><span class="ag-n">StarCadence</span><h3>Automações por etapas</h3><p>As automações são construídas a partir do relatório e ligadas às ferramentas que a empresa já usa. A equipa testa cada etapa antes de se avançar.</p></div>
    <div class="ag-c rv d3"><span class="ag-n">StarOrbit</span><h3>Acompanhamento mensal</h3><p>Monitorização, ajustes e manutenção todos os meses, para tudo continuar a funcionar depois da entrega.</p></div>
  </div>
</div></section>
<section class="sec"><div class="wrap lp-quem">
  <div class="so-foto rv">{manchas('m-b')}<figure class="ui"><img src="__FOTO__" alt="Pedro Pereira, fundador da Starmountain Flash"><figcaption>Pedro Pereira<span>Fundador</span></figcaption></figure></div>
  <div class="lp-quem-tx">
    <p class="etq rv">{ic('pessoa')}Quem está do outro lado</p>
    <h2 class="h2 rv d1">Fala sempre com <span class="sub">quem faz o trabalho.</span></h2>
    <ul class="ag-lista lp-lista rv d2">{lst(['Trabalho sozinho: na reunião, durante o projeto e depois da entrega, fala sempre comigo.', 'A Starmountain Flash é fornecedora digital da Universidade da Beira Interior.', 'Antes de aceder a qualquer programa da empresa, assino um compromisso de confidencialidade.'])}</ul>
  </div>
</div></section>
'''
    body += faq2('Antes de <span class="sub">marcar a reunião.</span>', [
        ('A reunião é mesmo gratuita?', 'Sim. Não tem custo nem compromisso. Serve para perceber se e onde a automação faz sentido na sua empresa.'),
        ('Tenho de preparar alguma coisa?', 'Não. Basta saber, por alto, que tarefas se repetem mais na equipa. O resto descobre-se na conversa.'),
        ('Preciso de mudar de programas?', 'Não. As automações ligam-se às ferramentas que a empresa já usa, como o email, o Excel ou o programa de gestão.'),
        ('E se não fizer sentido automatizar?', 'Digo-lho na reunião. Se uma automação não vale a pena, não a proponho.'),
        ('Trabalham com empresas fora da Covilhã?', 'Sim. As reuniões são online e o registo do StarMap é feito numa plataforma web.'),
    ])
    body += f'''<section class="fc"><div class="wrap"><div class="fc-caixa rv">
  <div class="fc-txt"><h2>Comece por saber <span class="sub">para onde vai o tempo.</span></h2><p>Marque a reunião gratuita de 30 minutos. Conversamos sobre a empresa e as tarefas que mais pesam à equipa.</p><div class="hero-ctas">{marcar()}</div>{alt}</div>
  <div class="fc-palco">{DASH}</div>
</div></div></section>
'''
    page('reuniao-gratuita.html', 'Reunião gratuita sobre automação · Starmountain Flash',
         'Numa conversa de 30 minutos, veja que tarefas repetidas da sua equipa vale a pena automatizar. Gratuita e sem compromisso.',
         '', body, '<meta name="robots" content="noindex, follow">', lp=True)
    ROTAS_V5['reuniao-gratuita.html'] = '/reuniao-gratuita'
_lp_auto()
open(OUT + 'rotas-v5.json', 'w').write(_json.dumps(ROTAS_V5, indent=1, ensure_ascii=False))
