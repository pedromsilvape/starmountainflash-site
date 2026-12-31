# ===== componentes v2 =====
_s = im.index('id="heroPalco" data-cresce>') + len('id="heroPalco" data-cresce>')
_e = im.index('<div class="marcas')
DASH = im[_s:_e].rstrip()
DASH = DASH[:DASH.rstrip().rfind('</div>')]  # tira o fecho do palco

def fc(titulo='Comece por saber <span class="sub">para onde vai o tempo.</span>', texto='Agende uma reunião de 30 minutos. Conversamos sobre a empresa e as tarefas que mais pesam à equipa, e sai a saber se o StarMap faz sentido para si.', b1=('Agendar reunião', 'contacto.html'), b2=('Ver o StarMap', 'starmap.html')):
    return f'''<section class="fc"><div class="wrap"><div class="fc-caixa rv">
  <div class="fc-txt"><h2>{titulo}</h2><p>{texto}</p><div class="hero-ctas"><a class="btn btn-esc" href="{b1[1]}">{b1[0]} {SETA}</a><a class="btn btn-cla" href="{b2[1]}">{b2[0]}</a></div></div>
  <div class="fc-palco">{DASH}</div>
</div></div></section>
'''
def fc_web(): return fc('Veja o novo site <span class="sub">antes de decidir.</span>', 'A proposta visual é gratuita. Se gostar e quiser avançar, marcamos uma reunião online para alinhar os detalhes.', ('Pedir proposta visual', 'contacto.html'), ('Ver o StarPrism', 'starprism.html'))

def pm(chip, titulo, lead, ctas):
    return f'''<header class="pm"><div class="pm-caixa">
  <span class="ph-chip rv"><i>Método</i>{chip}</span>
  <h1 data-pal>{titulo}</h1><p class="lead rv d2">{lead}</p><div class="hero-ctas rv d3">{ctas}</div>
</div></header>
'''
def ps(chip, titulo, lead, extra='', tag='Starmountain'):
    return f'''<header class="ps"><div class="wrap">
  <span class="ph-chip rv"><i>{tag}</i>{chip}</span>
  <h1 data-pal>{titulo}</h1><p class="lead rv d2">{lead}</p>{extra}
</div></header>
'''
def feat(blocos):
    AT = ' class="at"'
    navl = ''.join(f'<a href="#{i}"{AT if k == 0 else ""}>{n}</a>' for k, (i, n, h, p, l) in enumerate(blocos))
    corpo = ''
    for i, n, h, palco, linhas in blocos:
        ls = ''.join(f'<div class="linha"><h3>{a}</h3><p>{b}</p></div>' for a, b in linhas)
        corpo += f'<section class="fb" id="{i}"><h2 class="rv">{h}</h2><div class="fb-palco rv d1">{palco}</div><div class="linhas rv d2">{ls}</div></section>'
    return f'<div class="wrap feat"><nav class="feat-nav">{navl}</nav><div>{corpo}</div></div>'

def faq2(titulo, lst):
    return f'''<section class="sec sec-faq"><div class="wrap">
  <p class="etq rv">{ic('lista')}Perguntas</p><h2 class="h2 rv d1">{titulo}</h2>
  <div class="faq2 rv d2">{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in lst)}</div>
</div></section>
'''

# cartões de interface
reg_card = '''<div class="ui cx"><h4>Registar tarefa <span class="tag-ex">exemplo</span></h4>
  <div class="f-lab">O que fez?</div><div class="f-in">Passar encomendas do email para o Excel</div>
  <div class="f-lab">Quanto tempo demorou?</div><div class="f-in">40 minutos</div>
  <div class="f-lab">Com que ferramenta?</div><div class="f-chips"><span class="at">Email</span><span class="at">Excel</span><span>Programa de gestão</span></div>
  <div class="f-rod"><span>Dia 3 de 5</span><b>Registar</b></div></div>'''
rel_card = '''<div class="ui cx"><h4>Relatório <span class="tag-ex">exemplo</span></h4>
  <div class="rel-l"><span>Encomendas por email para o Excel</span><b>6h40/sem</b><span class="barra"><i style="--w:100%"></i></span></div>
  <div class="rel-l"><span>Faturas de fornecedores</span><b>4h55/sem</b><span class="barra"><i style="--w:74%"></i></span></div>
  <div class="rel-l"><span>Automatizar primeiro</span><span class="ok">encomendas</span></div>
  <div class="f-rod"><span>Apresentado em reunião</span><b>Ver relatório</b></div></div>'''
semana_card = '''<div class="ui cx"><h4>Semana StarMap <span class="tag-ex">exemplo</span></h4>
  <div class="est"><div>Reunião inicial<span class="ok">feita</span></div><div>Acessos à plataforma<span class="ok">enviados</span></div><div>Semana de registo<span class="aj">dia 3 de 5</span></div><div>Relatório e reunião<span class="tag-ex">no fim</span></div></div>
  <div class="f-rod"><span>Empresa de exemplo</span><b>Ver registos</b></div></div>'''
login_card = '''<div class="ui cx"><h4>Entrar no StarMap</h4>
  <div class="f-lab">Email</div><div class="f-in">nome@empresa.pt</div>
  <div class="f-lab">Palavra-passe</div><div class="f-in">••••••••••</div>
  <div class="f-rod"><span>Sem registo público</span><b>Entrar</b></div></div>'''
plano_card = '''<div class="ui cx"><h4>Plano por etapas <span class="tag-ex">exemplo</span></h4>
  <div class="pas"><div><i>1</i>Encomendas do email para o Excel<em>primeiro</em></div><div><i>2</i>Faturas de fornecedores<em>depois</em></div><div><i>3</i>Relatório semanal<em>depois</em></div></div>
  <div class="f-rod"><span>A partir do relatório StarMap</span><b>Aprovar plano</b></div></div>'''
passos_card = '''<div class="ui cx"><h4>Triagem de candidaturas <span class="ok">ativa</span></h4>
  <div class="f-lab">Quando corre?</div><div class="f-in">Sempre que chega uma candidatura por email</div>
  <div class="f-lab">Passos</div>
  <div class="pas"><div><i>1</i>Ler o CV e a vaga<em>IA</em></div><div><i>2</i>Criar o candidato sem duplicados<em>CRM</em></div><div><i>3</i>Atualizar a folha da equipa<em>Excel</em></div><div><i>4</i>Pedir confirmação à equipa<em>Email</em></div></div></div>'''
log_card = '''<div class="ui cx"><h4>Execuções de hoje <span class="tag-ex">exemplo</span></h4>
  <div class="est"><div>09:12 · Candidatura recebida<span class="ok">concluída</span></div><div>10:47 · Candidatura recebida<span class="ok">concluída</span></div><div>11:30 · Pedido de orçamento<span class="ok">concluída</span></div><div>14:05 · Candidatura recebida<span class="aj">a aguardar confirmação</span></div></div>
  <div class="f-rod"><span>Etapa 2 de 3 · em teste</span><b>Ver passos</b></div></div>'''
ferr_card = '''<div class="ui cx"><h4>Ligações <span class="tag-ex">exemplo</span></h4>
  <div class="f-chips"><span class="at">Email</span><span class="at">Excel</span><span>Google Sheets</span><span class="at">CRM</span><span>Programa de gestão</span><span>Formulários do site</span><span>Calendário</span></div>
  <div class="f-rod"><span>As que a empresa já usa</span><b>Ver todas</b></div></div>'''
est_card = '''<div class="ui cx"><h4>Automações da empresa <span class="tag-ex">exemplo</span></h4>
  <div class="est"><div>Triagem de candidaturas<span class="ok">a funcionar</span></div><div>Marcação de entrevistas<span class="ok">a funcionar</span></div><div>Relatório semanal<span class="ok">a funcionar</span></div><div>Pedidos de orçamento<span class="aj">em ajuste</span></div><div>Website<span class="ok">a funcionar</span></div></div>
  <div class="f-rod"><span>Atualizado hoje</span><b>Ver estado</b></div></div>'''
ajuste_card = '''<div class="ui cx"><h4>Ajuste <span class="aj">em curso</span></h4>
  <div class="f-lab">O que mudou?</div><div class="f-in">O CRM passou a ter um campo novo obrigatório</div>
  <div class="f-lab">O que se fez</div><div class="pas"><div><i>1</i>Passo 2 atualizado<em>CRM</em></div><div><i>2</i>Teste com um caso real<em>feito</em></div></div>
  <div class="f-rod"><span>Exemplo</span><b>Fechar ajuste</b></div></div>'''
rev_card = '''<div class="ui cx"><h4>Revisão mensal <span class="tag-ex">exemplo</span></h4>
  <div class="rel-l"><span>Ajustes feitos</span><b>2</b></div>
  <div class="rel-l"><span>Ferramenta atualizada</span><b>CRM</b></div>
  <div class="rel-l"><span>Proposta para o próximo mês</span><span class="aj">nova etapa</span></div>
  <div class="f-rod"><span>Dezembro</span><b>Abrir revisão</b></div></div>'''
prop_card = '''<div class="ui cx"><h4>Proposta visual <span class="ok">gratuita</span></h4>
  <div class="rel-l"><span>Página inicial desenhada</span><span class="ok">pronta</span></div>
  <div class="rel-l"><span>Com a identidade da empresa</span><span class="ok">sim</span></div>
  <div class="rel-l"><span>Compromisso</span><b>nenhum</b></div>
  <div class="rel-l"><span>Orçamento</span><span class="aj">só se quiser avançar</span></div>
  <div class="f-rod"><span>Enviada por email</span><b>Ver proposta</b></div></div>'''
def site_card(k, d): return f'''<div class="ui cx" style="padding:10px;width:min(520px,88%)"><div class="mini-b" style="border:0"><i></i><i></i><i></i><span>{d}</span></div><img src="{B64(imgs[k])}" alt="" style="display:block;width:100%;aspect-ratio:16/10;object-fit:cover;object-position:top;border-radius:8px"></div>'''
inc_card = '''<div class="ui cx"><h4>Antes de publicar <span class="tag-ex">lista</span></h4>
  <div class="est"><div>Formulário e WhatsApp<span class="ok">testados</span></div><div>Privacidade e cookies<span class="ok">feitas</span></div><div>Livro de Reclamações<span class="ok">ligado</span></div><div>Domínio em nome da empresa<span class="ok">sim</span></div></div>
  <div class="f-rod"><span>StarPrism</span><b>Publicar</b></div></div>'''
def palco(c, card): return manchas(c) + card

# ---------- STARMAP ----------
body = pm('StarMap · diagnóstico', 'Antes de automatizar, <span class="sub">veja para onde vai o seu tempo.</span>', 'Durante uma semana, a sua equipa regista as tarefas numa plataforma própria. No fim recebe um relatório com o que vale a pena automatizar primeiro, e porquê.', f'<a class="btn btn-esc" href="contacto.html">Pedir o StarMap {SETA}</a><a class="btn btn-cla" href="#semana">Como funciona</a>')
body += feat([
 ('medir', 'Medir', 'Antes de decidir, <span class="sub">veja o tempo real da equipa.</span>', palco('m-a', reg_card), [('Onde vai o tempo', 'Por pessoa e por tipo de tarefa, com as horas de cada semana.'), ('O que depende de uma só pessoa', 'Os processos que param quando alguém falta ou sai.'), ('O que não vale a pena', 'O relatório também diz o que não compensa automatizar.')]),
 ('semana', 'A semana', 'Uma semana, <span class="sub">quatro passos.</span>', palco('m-b', semana_card), [('Reunião inicial · dia 1', 'Para conhecer a história da empresa e a equipa antes dos números.'), ('Acessos à plataforma · dia 1', 'Cada pessoa recebe um acesso e explico como registar.'), ('Semana de registo · 5 dias úteis', 'O que fez, quanto tempo levou e com que ferramenta.'), ('Relatório e reunião · no fim', 'Onde vai o tempo, o que automatizar primeiro e porquê, apresentado em reunião.')]),
 ('relatorio', 'Relatório', 'Um relatório que diz <span class="sub">o que fazer a seguir.</span>', palco('m-a', rel_card), [('Tempo por pessoa e por tarefa', 'As horas de cada tarefa repetida, ordenadas por peso na semana.'), ('O que automatizar primeiro', 'E o que não vale a pena, com a razão de cada escolha.'), ('Estimativa de retorno', 'Com um plano por fases, para decidir com números.')]),
 ('dados', 'Os dados', 'Os dados da empresa <span class="sub">ficam protegidos.</span>', palco('m-c', login_card), [('Confidencialidade assinada', 'Antes de aceder a qualquer programa da empresa, assino um compromisso de confidencialidade.'), ('Dados separados por empresa', 'Cada empresa tem a sua área na plataforma, sem misturas.'), ('Acesso por email e palavra-passe', 'Só entra quem recebe acesso. Não há registo público.')]),
])
body += faq2('Perguntas <span class="sub">sobre o StarMap.</span>', [('Quanto custa?', 'O valor é apresentado na reunião inicial, antes de qualquer compromisso.'), ('Preciso de mudar de programas?', 'Não. Durante a semana a equipa trabalha como sempre e regista as tarefas. O levantamento inclui as ferramentas que já usa.'), ('E se o relatório disser que não compensa?', 'Fica a saber isso com dados. O relatório diz o que vale a pena automatizar e o que não vale, e a decisão de avançar é sempre sua.'), ('O que acontece depois?', 'Se decidir avançar, o relatório passa a ser o plano do StarCadence. Depois da entrega, o StarOrbit mantém tudo a funcionar.')])
body += fc()
page('starmap.html', 'StarMap · Diagnóstico de automação · Starmountain Flash', 'Antes de automatizar, veja para onde vai o seu tempo. Diagnóstico de uma semana com relatório.', 'starmap.html', body)

# ---------- STARCADENCE ----------
body = pm('StarCadence · automações', 'O trabalho repetido <span class="sub">passa a correr sozinho.</span>', 'As automações saídas do StarMap são construídas por etapas e ligadas às ferramentas que a empresa já usa. A equipa testa cada etapa antes de se avançar.', f'<a class="btn btn-esc" href="starmap.html">Começar pelo StarMap {SETA}</a><a class="btn btn-cla" href="ferramentas.html">Ver ferramentas</a>')
body += feat([
 ('plano', 'Plano', 'Primeiro mede-se. <span class="sub">Depois automatiza-se o que compensa.</span>', palco('m-b', plano_card), [('Sempre depois do StarMap', 'Ninguém entra no StarCadence sem passar pelo StarMap. É o relatório que diz o que automatizar primeiro e porquê.'), ('Plano escrito antes de pagar', 'O que se automatiza, em que etapas e por que valor, fica definido antes de qualquer pagamento.'), ('A ordem vem do relatório', 'Começa pelo que o relatório põe em primeiro lugar.')]),
 ('etapas', 'Etapas', 'Uma etapa de cada vez, <span class="sub">sempre testada.</span>', palco('m-a', passos_card), [('Construção por etapas', 'Cada automação é ligada às ferramentas que a empresa já usa. Nada muda de uma vez.'), ('Testes com a equipa', 'A equipa usa a automação no dia a dia e só depois se avança para a etapa seguinte.'), ('Uma pessoa decide quando é preciso', 'Nos passos que precisam de decisão, a automação pode pedir confirmação a alguém da equipa.')]),
 ('tarefas', 'Tarefas', 'As tarefas que ninguém conta, <span class="sub">mas que ocupam a semana.</span>', palco('m-b', log_card), [('Registos em duplicado', 'O mesmo dado no programa, no Excel e no email, passado à mão de um lado para o outro.'), ('Respostas repetidas', 'Pedidos de informação e confirmações que têm quase sempre a mesma resposta.'), ('Mapas e relatórios', 'O relatório semanal ou o mapa de encomendas atualizados à mão.'), ('Documentos', 'Encomendas, guias e formulários que chegam por email e têm de ser lidos e lançados.')]),
 ('ferramentas', 'Ferramentas', 'Funciona com o que <span class="sub">a empresa já usa.</span>', palco('m-c', ferr_card), [('Sem programas novos', 'As automações ligam-se às ferramentas atuais. A equipa não tem de aprender um programa novo.'), ('As ligações possíveis', 'Email, Excel, CRM, calendário e outras. <a href="ferramentas.html">Ver a lista de ferramentas</a>.'), ('Depois da entrega', 'A automação passa para o StarOrbit, para continuar a funcionar.')]),
])
body += faq2('Perguntas <span class="sub">sobre o StarCadence.</span>', [('Posso começar diretamente pelo StarCadence?', 'Não. Todas as automações partem do relatório do StarMap, para se saber o que compensa automatizar primeiro.'), ('Quanto custa?', 'O valor é definido a partir do relatório do StarMap e fica escrito no plano, antes de qualquer pagamento.'), ('Tenho de trocar de programas?', 'Não. As automações ligam-se às ferramentas que a empresa já usa.'), ('E se alguma coisa deixar de funcionar?', 'É para isso que existe o StarOrbit: monitorização, ajustes e manutenção todos os meses.')])
body += fc()
page('starcadence.html', 'StarCadence · Automações · Starmountain Flash', 'O trabalho repetido passa a correr sozinho. Automações construídas por etapas a partir do StarMap.', 'starcadence.html', body)

# ---------- STARORBIT ----------
body = pm('StarOrbit · acompanhamento', 'Continua a funcionar <span class="sub">depois da entrega.</span>', 'Monitorização, ajustes e manutenção todos os meses. Se uma ferramenta muda ou um processo cresce, a automação acompanha.', f'<a class="btn btn-esc" href="contacto.html">Falar sobre o StarOrbit {SETA}</a><a class="btn btn-cla" href="#monitorizar">O que inclui</a>')
body += feat([
 ('monitorizar', 'Monitorizar', 'Alguém atento <span class="sub">ao que já está a funcionar.</span>', palco('m-c', est_card), [('Monitorização', 'As automações e o site são acompanhados, para se perceber cedo quando algo falha.'), ('Automações e website juntos', 'Os sites feitos com o StarPrism também podem ficar aqui.'), ('Contacto direto', 'Fala sempre com quem fez o trabalho.')]),
 ('ajustar', 'Ajustar', 'Quando algo muda, <span class="sub">a automação acompanha.</span>', palco('m-b', ajuste_card), [('Ajustes', 'Quando uma ferramenta muda ou um processo cresce, a automação é ajustada.'), ('Manutenção', 'Atualizações e correções feitas sem ter de abrir um projeto novo.'), ('Evolução', 'Novas etapas ou automações, sempre a partir do que já existe.')]),
 ('rever', 'Rever', 'Uma revisão <span class="sub">todos os meses.</span>', palco('m-a', rev_card), [('O que foi feito', 'Os ajustes e as correções do mês, num só sítio.'), ('O que se propõe a seguir', 'O que faz sentido mudar ou acrescentar no mês seguinte.'), ('Três níveis', 'Essencial, Ativo e Parceiro, consoante o que fica acompanhado.')]),
])
body += faq2('Perguntas <span class="sub">sobre o StarOrbit.</span>', [('O acompanhamento é obrigatório?', 'Não. Também pode pedir alterações pontuais, sem compromisso mensal.'), ('Serve para websites?', 'Sim. Os sites feitos com o StarPrism também podem ficar acompanhados no StarOrbit.'), ('Posso mudar de nível?', 'Sim. Se passar a ter mais automações ou um site maior, o nível ajusta-se.')])
body += fc()
page('starorbit.html', 'StarOrbit · Acompanhamento mensal · Starmountain Flash', 'Monitorização, ajustes e manutenção todos os meses, para automações e websites.', 'starorbit.html', body)

# ---------- STARPRISM ----------
body = pm('StarPrism · websites', 'Veja o novo site da empresa <span class="sub">antes de decidir.</span>', 'O StarPrism começa por uma proposta visual gratuita. Só depois, se gostar e quiser avançar, se fala de orçamento.', f'<a class="btn btn-esc" href="contacto.html">Pedir proposta visual {SETA}</a><a class="btn btn-cla" href="trabalhos.html">Ver trabalhos</a>')
body += feat([
 ('proposta', 'Proposta', 'Primeiro vê. <span class="sub">Depois decide.</span>', palco('m-b', prop_card), [('Proposta visual gratuita', 'Desenho a página inicial do novo site com a identidade da sua empresa, sem custo nem compromisso.'), ('Reunião online, se quiser avançar', 'Para alinhar os detalhes: páginas, conteúdos e o que o site tem de fazer.'), ('Orçamento e prazo', 'Ajustados ao que pedir, com o prazo definido antes de começar.')]),
 ('medida', 'Feito à medida', 'Feito à medida, <span class="sub">do desenho ao código.</span>', palco('m-a', site_card('planet', 'comunidadeplanet.pt')), [('Design à medida', 'Sem modelos prontos. Cada site tem identidade própria.'), ('Feito em código', 'Desenvolvido em Next.js, sem depender de construtores de sites.'), ('Primeiro para telemóvel', 'Pensado para quem visita a partir do telemóvel.'), ('Google e assistentes de IA', 'SEO técnico e conteúdo organizado para aparecer nas respostas de assistentes como o ChatGPT.')]),
 ('inclui', 'O que inclui', 'Tudo o que um site <span class="sub">de empresa precisa.</span>', palco('m-c', inc_card), [('Contactos que funcionam', 'Formulário, WhatsApp e telefone ligados e testados.'), ('Páginas legais', 'Privacidade, cookies, termos e ligação ao Livro de Reclamações.'), ('Domínio da empresa', 'Registado em nome da empresa, que fica com a titularidade.'), ('Também lojas online', 'Com faturação, envios e gestão de stock incluídos.')]),
])
body += f'''<section class="sec sec-seg"><div class="wrap"><div class="trab-top rv"><h3>Trabalhos entregues. <span class="sub">Cada um com identidade própria.</span></h3><a class="btn btn-cla" href="trabalhos.html">Ver todos {SETA}</a></div><div class="trab-fita rv d1"><div class="fita">__MINIS__</div></div></div></section>'''
body += faq2('Perguntas <span class="sub">sobre o StarPrism.</span>', [('A proposta visual é mesmo gratuita?', 'Sim. Não tem custo nem compromisso. O orçamento só é enviado depois, se gostar e quiser avançar.'), ('Quanto tempo demora um site?', 'O prazo é definido antes de começar, de acordo com o que o site tem de ter.'), ('Tenho de enviar textos e fotografias?', 'Ajudam, mas não são obrigatórios para começar.'), ('O que é o GEO?', 'É preparar o conteúdo do site para aparecer nas respostas de assistentes de IA, como o ChatGPT, além do Google.')])
body += fc_web()
page('starprism.html', 'StarPrism · Websites · Starmountain Flash', 'Veja o novo site da empresa antes de decidir. Proposta visual gratuita.', 'starprism.html', body)

# ---------- FERRAMENTAS ----------
FER = [('GM', 'Gmail', 'Email', 'Ler pedidos que chegam por email, responder aos repetidos e arquivar anexos.'), ('OL', 'Outlook', 'Email', 'O mesmo trabalho, para empresas que usam Microsoft 365.'), ('XL', 'Excel', 'Folhas de cálculo', 'Atualizar mapas e tabelas sem copiar dados à mão.'), ('GS', 'Google Sheets', 'Folhas de cálculo', 'Folhas partilhadas atualizadas a partir de outras ferramentas.'), ('GD', 'Google Drive', 'Ficheiros', 'Guardar e organizar documentos recebidos nas pastas certas.'), ('WA', 'WhatsApp Business', 'Mensagens', 'Respostas a pedidos frequentes e avisos a clientes.'), ('HS', 'HubSpot', 'CRM', 'Criar contactos e registar atividade sem duplicados.'), ('MO', 'Monday.com', 'Gestão de trabalho', 'Criar e atualizar tarefas a partir de pedidos e emails.'), ('NO', 'Notion', 'Documentação', 'Manter processos e registos atualizados.'), ('GC', 'Google Calendar', 'Agenda', 'Marcar e confirmar reuniões, visitas e entrevistas.'), ('FS', 'Formulários do site', 'Website', 'Enviar cada pedido do site para o sítio certo, já organizado.'), ('PG', 'Programa de gestão', 'Faturação e ERP', 'Ligação avaliada caso a caso no StarMap.')]
fer = ''.join(f'<div class="fe rv"><div class="fe-top"><span class="fe-ic">{a}</span><span><b>{n}</b><small>{c}</small></span></div><p>{d}</p></div>' for a, n, c, d in FER)
body = ps('Ferramentas', 'Automações ligadas <span class="sub">às ferramentas que já usa.</span>', 'A equipa continua a trabalhar nos mesmos programas. As automações ligam-se a eles.', f'<label class="ps-busca rv d3"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="6"/><path d="M20 20l-4-4"/></svg><input id="buscaFe" placeholder="Procurar ferramenta"></label>', 'Integrações')
body += f'''<section class="pcorpo"><div class="wrap"><div class="ferram">{fer}</div><p class="fe-nota rv">Usa outra ferramenta? <a href="contacto.html">Diga qual</a>. A ligação é avaliada no StarMap.</p></div></section>'''
body += fc()
page('ferramentas.html', 'Ferramentas · Starmountain Flash', 'As ferramentas a que as automações da Starmountain Flash se podem ligar.', 'ferramentas.html', body)

# ---------- TRABALHOS ----------
CL = [('ubi', 'UBI', 'dei.ubi.pt', 'Site para uma iniciativa da Universidade da Beira Interior, um de três feitos para a universidade.'),
      ('planet', 'Planet Trading', 'comunidadeplanet.pt', 'Landing page em 3D, feita com WebGL, com o formulário ligado a um CRM.'),
      ('studyos', 'StudyOS', 'gestaocrew.pt', 'Plataforma de estudo por subscrição para estudantes de Gestão, com área de membros e funcionalidades com IA.'),
      ('beatriz', 'Beatriz Nunes', 'personaltrainerbeatriznunes.pt', 'Redesign com mais impacto visual em cada secção, mantendo os textos e a marca.'),
      ('diogo', 'Diogo Costa', 'coachdiogocosta.pt', 'Website para um personal trainer, com identidade própria.'),
      ('sara', 'Sara Marques', 'sararmarques.pt', 'Site e identidade visual para serviços administrativos.'),
      ('lgbt', 'UBI · LGBT Health', 'lgbthealth.ubi.pt', 'Outro dos três sites feitos para iniciativas da Universidade da Beira Interior.')]
CASO = {'ubi': 'trabalhos--ubi.html', 'planet': 'trabalhos--planet-trading.html', 'studyos': 'trabalhos--studyos.html', 'beatriz': 'trabalhos--beatriz-nunes.html', 'lgbt': 'trabalhos--ubi.html#lgbthealth'}
def _cl_link(k, u): return f'href="{CASO[k]}"' if k in CASO else f'href="https://{u}" target="_blank" rel="noopener"'
cl = ''.join(f'<a class="cl-c rv{" d1" if i % 2 else ""}" {_cl_link(k, u)}><div class="img"><img src="{B64(imgs[k])}" alt="{n}" loading="lazy"></div><div class="tx"><span class="marca-c"><i>{n[0]}</i>{n}</span><h3>{d}</h3><span class="ver">{"Ver o caso ›" if k in CASO else "Ver site ↗"}</span></div></a>' for i, (k, n, u, d) in enumerate(CL))
body = ps('Trabalhos', 'Cada projeto <span class="sub">com identidade própria.</span>', 'Sites institucionais, landing pages, plataformas e redesigns. Nenhum parte de um modelo pronto.', '', '+8 projetos')
body += f'<section class="pcorpo"><div class="wrap"><div class="cl">{cl}</div></div></section>'
body += fc_web()
page('trabalhos.html', 'Trabalhos · Starmountain Flash', 'Sites institucionais, landing pages, plataformas e redesigns com identidade própria.', 'trabalhos.html', body)

# ---------- SOBRE ----------
body = ps('Sobre', 'Software para empresas <span class="sub">que querem crescer.</span>', 'A Starmountain Flash é uma empresa de tecnologia nascida na Serra da Estrela. Constrói software para empresas que querem crescer sem aumentar o trabalho manual.', '', 'Empresa')
body += f'''<section><div class="wrap">
  <div class="so-foto rv">{manchas('m-b')}<figure class="ui"><img src="__FOTO__" alt="Pedro Pereira, fundador da Starmountain Flash"><figcaption>Pedro Pereira<span>Fundador</span></figcaption></figure></div>
  <div class="nums">
    <div class="num rv"><b>+8</b><span>projetos entregues, de sites a plataformas.</span></div>
    <div class="num rv d1"><b>3</b><span>sites para a Universidade da Beira Interior.</span></div>
    <div class="num rv d2"><b>~3</b><span>anos a construir para a web.</span></div>
    <div class="num rv d3"><b>1</b><span>plataforma própria em uso: o StarMap.</span></div>
  </div>
</div></section>
<section class="sec"><div class="wrap">
  <div class="cab centro"><p class="etq rv">{ic('escudo')}Como trabalho</p><h2 class="h2 rv d1">Os princípios <span class="sub">de cada projeto.</span></h2></div>
  <div class="princ">
    <div class="pr-c rv"><b>01</b><h3>Ver antes de pagar</h3><p>Nos websites, a proposta visual vem antes do orçamento e é gratuita.</p></div>
    <div class="pr-c rv d1"><b>02</b><h3>Tudo por escrito</h3><p>Sabe o que vai ser feito, em que etapas e por que valor, antes de qualquer pagamento.</p></div>
    <div class="pr-c rv d2"><b>03</b><h3>Contacto direto</h3><p>Fala sempre com quem faz o trabalho, do primeiro contacto à entrega.</p></div>
    <div class="pr-c rv d3"><b>04</b><h3>Dizer o que não compensa</h3><p>Se uma automação ou uma página não vale a pena, digo-o, com base em dados.</p></div>
  </div>
  <div class="mv">
    <div class="mv-palco rv">{manchas('m-a')}{rel_card}</div>
    <div><p class="etq rv">{ic('radar')}Missão</p><h2 class="rv d1">Tirar das equipas <span class="sub">o trabalho repetitivo.</span></h2><p class="rv d2">Para que a empresa cresça e a equipa respire. As tarefas que se repetem passam a correr sozinhas, e as pessoas ficam com o trabalho que precisa delas.</p></div>
  </div>
  <div class="mv inv">
    <div><p class="etq rv">{ic('globo')}Visão</p><h2 class="rv d1">Uma empresa tecnológica portuguesa <span class="sub">com produtos próprios.</span></h2><p class="rv d2">O StarMap é o primeiro: uma plataforma desenhada e construída aqui, já em uso nos diagnósticos.</p></div>
    <div class="mv-palco rv">{manchas('m-c')}{login_card}</div>
  </div>
</div></section>
<section class="sec sec-cinza"><div class="wrap" style="max-width:760px">
  <p class="etq rv">{ic('pessoa')}Quem está por trás</p><h2 class="h2 rv d1">Olá, sou o Pedro.</h2>
  <div class="corpo-carta rv d2"><p>Comecei a fazer sites há cerca de três anos, por gosto. Hoje a Starmountain Flash constrói software para <b>empresas que querem crescer sem aumentar o trabalho manual</b>.</p><p>Trabalho sozinho, por isso fala sempre comigo: na primeira reunião, durante o projeto e depois da entrega.</p><p>O nome junta a Serra da Estrela, onde a empresa nasceu, à rapidez de execução que procuro em cada projeto.</p></div>
  <div class="assin rv d3"><i></i><span>Pedro Pereira<small>Fundador da Starmountain Flash</small></span></div>
</div></section>
<section class="sec"><div class="wrap">
  <div class="cab"><p class="etq rv">{ic('pin')}Percurso</p><h2 class="h2 rv d1">Até à Starmountain Flash.</h2></div>
  <div class="percurso">
    <div class="pc rv"><small>01</small><h3>Formação militar</h3><p>Com missão internacional e medalha de reconhecimento nacional.</p></div>
    <div class="pc rv d1"><small>02</small><h3>Lisboa e Estados Unidos</h3><p>Viveu em Lisboa e nos EUA antes de se fixar na Covilhã.</p></div>
    <div class="pc rv d2"><small>03</small><h3>Técnico de contabilidade</h3><p>O contacto diário com o trabalho administrativo das empresas.</p></div>
    <div class="pc rv d3"><small>04</small><h3>Starmountain Flash</h3><p>Começou como gosto por fazer sites e passou a serviço para empresas.</p></div>
    <div class="pc rv d4"><small>05</small><h3>Fornecedor da UBI</h3><p>Três sites para iniciativas da Universidade da Beira Interior.</p></div>
  </div>
  <div class="cert" style="margin-top:60px">
    <div class="rv"><span class="ic">{ic('chapeu')}</span><span>Licenciatura em Gestão<small>Universidade Aberta · em curso</small></span></div>
    <div class="rv d1"><span class="ic">{ic('grafico')}</span><span>Google Analytics<small>Certificação válida até agosto de 2027</small></span></div>
    <div class="rv d2"><span class="ic">{ic('carro')}</span><span>Shopify Partner<small>Programa de parceiros da Shopify</small></span></div>
  </div>
</div></section>
'''
body += fc()
page('sobre.html', 'Sobre · Starmountain Flash', 'A Starmountain Flash é uma empresa de tecnologia nascida na Serra da Estrela.', 'sobre.html', body)

# ---------- CONTACTO ----------
body = f'''<section><div class="wrap ct">
  <div>
    <h1 data-pal>Fale com <span class="sub" style="color:var(--tinta-3)">a Starmountain.</span></h1>
    <p class="lead rv d2">Para pedir o StarMap, uma proposta visual de website, ou só para perceber por onde começar. Responde-lhe sempre quem faz o trabalho.</p>
    <div class="ct-vias rv d3">
      <a class="ct-via" href="#formulario">{ic('cal')}<span><small>Agendar reunião</small><b>30 minutos, online</b></span></a>
      <a class="ct-via" href="https://wa.me/351937800553">{ic('chat')}<span><small>WhatsApp · 09:00 às 20:30</small><b>+351 937 800 553</b></span></a>
      <a class="ct-via" href="mailto:geral@starmountainflash.pt">{ic('mail')}<span><small>Email</small><b>geral@starmountainflash.pt</b></span></a>
    </div>
  </div>
  <form class="ct-form rv d2" id="formulario" data-form>
    <div class="campos">
      <div><label for="f-nome">Nome*</label><input id="f-nome" name="nome" required autocomplete="name" placeholder="O seu nome"></div>
      <div><label for="f-emp">Empresa*</label><input id="f-emp" name="empresa" required autocomplete="organization" placeholder="Nome da empresa"></div>
      <div><label for="f-mail">Email*</label><input id="f-mail" name="email" required type="email" autocomplete="email" placeholder="nome@empresa.pt"></div>
      <div><label for="f-tel">Telefone</label><input id="f-tel" name="telefone" type="tel" autocomplete="tel" placeholder="Opcional"></div>
      <div class="full"><label for="f-serv">O que procura?*</label><select id="f-serv" name="servico" required><option value="">Escolher…</option><option>Automações (StarMap)</option><option>Website (proposta visual gratuita)</option><option>Acompanhamento (StarOrbit)</option><option>Ainda não sei</option></select></div>
      <div class="full"><label for="f-msg">Mensagem</label><textarea id="f-msg" name="mensagem" placeholder="Que tarefas tiram mais tempo à sua equipa?"></textarea></div>
    </div>
    <input type="text" name="website" tabindex="-1" autocomplete="off" class="armadilha" aria-hidden="true">
    <button class="btn btn-esc" type="submit">Enviar pedido {SETA}</button>
    <p class="aviso-f">Os dados servem só para responder a este pedido. Resposta no próximo dia útil.</p>
    <p class="enviado" style="text-align:center;margin-top:10px">Pedido enviado. Respondo no próximo dia útil.</p>
  </form>
</div></section>
'''
body += faq2('Antes <span class="sub">de escrever.</span>', [('Por onde começo?', 'Se o problema é tempo perdido em tarefas repetidas, comece pelo StarMap. Se precisa de um site, comece pela proposta visual gratuita.'), ('Trabalham com empresas fora da Covilhã?', 'Sim. As reuniões podem ser online e o registo do StarMap é feito numa plataforma web.'), ('Quanto tempo demora a resposta?', 'Respondo no próximo dia útil, por email ou WhatsApp.')])
page('contacto.html', 'Contacto · Starmountain Flash', 'Agende uma reunião, envie mensagem por WhatsApp ou escreva para geral@starmountainflash.pt.', 'contacto.html', body)


# ---------- BLOG ----------
BU = 'https://starmountainflash.pt/blog/'
ART = [('2027-01-04', '4 jan. 2027', 'Automação', 'Como implementar IA numa PME em 2027: um plano trimestre a trimestre', 'como-implementar-ia-pme', 'trimestres', 'm-a'),
       ('2026-12-12', '12 dez. 2026', 'Automação', 'Encomendas por email e PDF: como a IA as passa para o teu sistema sem ninguém as copiar à mão', 'automatizar-encomendas-pdf-ia', 'encomenda', 'm-c'),
       ('2026-12-07', '7 dez. 2026', 'Automação', 'Email da empresa com IA: triagem, respostas repetidas e anexos sem trabalho manual', 'email-empresa-ia', 'email', 'm-b'),
       ('2026-12-04', '4 dez. 2026', 'Automação', 'Trabalho repetitivo: quantas horas a tua equipa perde por semana', 'automatizar-tarefas-repetitivas', 'relogio', 'm-a'),
       ('2026-11-29', '29 nov. 2026', 'Automação', 'Como automatizar com IA sem pôr em risco os dados da tua empresa', 'automacao-ia-seguranca-dados-pme', 'escudo', 'm-c'),
       ('2026-11-26', '26 nov. 2026', 'Automação', 'Porque falham as automações com IA nas empresas (e como evitar)', 'porque-falham-automacoes-ia-empresas', 'quebra', 'm-b'),
       ('2026-11-11', '11 nov. 2026', 'Websites', 'O que acontece a um site quando ninguém trata dele', 'manutencao-site-o-que-acontece', 'janela', 'm-a'),
       ('2026-11-02', '2 nov. 2026', 'SEO e IA', 'Modo IA do Google: como uma empresa aparece nas respostas', 'modo-ia-google-empresas', 'lupa', 'm-c'),
       ('2026-10-31', '31 out. 2026', 'SEO e IA', 'O que o ChatGPT precisa para recomendar a tua empresa em Portugal', 'aparecer-no-chatgpt-empresa-portugal', 'conversa', 'm-b'),
       ('2026-10-31', '31 out. 2026', 'Automação', 'Um assistente de IA que conhece os documentos da tua empresa', 'assistente-ia-documentos-empresa', 'docs', 'm-a'),
       ('2026-10-31', '31 out. 2026', 'SEO e IA', 'Avaliações Google: o que pedir, quando pedir e o que a Google proíbe', 'avaliacoes-google-pedir-e-responder', 'estrela', 'm-c'),
       ('2026-10-21', '21 out. 2026', 'Websites', 'O meu site não aparece no Google: porquê e como resolver', 'site-nao-aparece-no-google', 'radar', 'm-b'),
       ('2026-10-14', '14 out. 2026', 'Automação', 'O que automatizar primeiro numa PME: exemplos e um método para decidir', 'o-que-automatizar-primeiro-pme', 'barras', 'm-a'),
       ('2026-10-14', '14 out. 2026', 'Websites', 'WordPress, Wix ou site à medida: qual escolher para a sua empresa?', 'wordpress-wix-ou-site-a-medida', 'tres', 'm-c'),
       ('2026-10-09', '9 out. 2026', 'Automação', 'Como ligar o formulário do site ao CRM e ao email', 'ligar-formulario-site-crm-email', 'nos', 'm-b'),
       ('2026-09-29', '29 set. 2026', 'Websites', 'Como aparecer no Google em 2026: guia prático para PME em Portugal', 'como-aparecer-google-seo-pme-portugal', 'pino', 'm-a'),
       ('2026-08-21', '21 ago. 2026', 'Automação', 'Quando é que o teu negócio precisa mesmo de automatizar', 'quando-automatizar-o-teu-negocio', 'sinais', 'm-c')]
ART_SVG = {
 'trimestres': '<rect x="36" y="24" width="128" height="74" rx="7"/><path d="M36 42h128M68 16v14M132 16v14"/><path d="M68 42v56M100 42v56M132 42v56" stroke-dasharray="2 4"/><path d="M45 70l5 5 10-11"/><circle cx="84" cy="70" r="5"/><circle cx="116" cy="70" r="5"/><circle cx="148" cy="70" r="5"/>',
 'encomenda': '<rect x="34" y="22" width="52" height="70" rx="5"/><path d="M44 38h32M44 50h32M44 62h20" stroke-dasharray="2 4"/><path d="M44 78h22"/><path d="M96 58h22"/><path d="M112 52l6 6-6 6"/><rect x="126" y="36" width="46" height="44" rx="6"/><path d="M126 50h46"/><path d="M138 64l6 6 12-12"/>',
 'email': '<rect x="40" y="28" width="120" height="70" rx="8"/><path d="M40 36l60 38 60-38"/><path d="M52 88h34M114 88h34" stroke-dasharray="2 4"/><path d="M146 20l14 0M153 13v14"/>',
 'relogio': '<circle cx="100" cy="60" r="44"/><circle cx="100" cy="60" r="38" stroke-dasharray="1 5.6"/><circle cx="100" cy="60" r="14"/><path d="M100 16v88M56 60h88M100 60l-30 18"/><circle cx="70" cy="78" r="2.5"/>',
 'escudo': '<path d="M100 14l38 14v28c0 26-17 44-38 52-21-8-38-26-38-52V28z"/><path d="M100 24l28 10v22c0 20-12 34-28 41" stroke-dasharray="2 4"/><path d="M84 60l11 11 22-24"/>',
 'quebra': '<rect x="40" y="44" width="46" height="32" rx="8"/><rect x="114" y="44" width="46" height="32" rx="8"/><path d="M86 60h8M106 60h8" /><path d="M97 50l6 20M100 36v-8M100 92v8M84 34l-5-6M116 86l5 6" stroke-dasharray="2 3"/>',
 'janela': '<rect x="42" y="22" width="116" height="78" rx="6"/><path d="M42 36h116"/><circle cx="51" cy="29" r="2"/><circle cx="59" cy="29" r="2"/><path d="M56 52h50M56 62h34M56 78h88M56 88h60" stroke-dasharray="3 4"/><rect x="118" y="48" width="26" height="22" rx="3"/>',
 'lupa': '<circle cx="90" cy="54" r="30"/><circle cx="90" cy="54" r="20" stroke-dasharray="2 4"/><path d="M112 76l28 28"/><path d="M80 54h20M90 44v20"/>',
 'conversa': '<path d="M44 26h76a8 8 0 0 1 8 8v30a8 8 0 0 1-8 8H72l-16 14V72H44a8 8 0 0 1-8-8V34a8 8 0 0 1 8-8z"/><path d="M98 52h56a8 8 0 0 1 8 8v24a8 8 0 0 1-8 8h-8v12l-14-12H98a8 8 0 0 1-8-8v-6"/><path d="M52 42h52M52 54h36" stroke-dasharray="2 4"/>',
 'docs': '<rect x="66" y="30" width="62" height="76" rx="5"/><path d="M74 22h58a5 5 0 0 1 5 5v70"/><path d="M82 14h56a5 5 0 0 1 5 5v68" stroke-dasharray="2 4"/><path d="M76 50h42M76 62h42M76 74h28"/>',
 'estrela': '<path d="M100 18l12 26 28 3-21 19 6 28-25-14-25 14 6-28-21-19 28-3z"/><circle cx="100" cy="60" r="48" stroke-dasharray="1 6"/>',
 'radar': '<circle cx="100" cy="60" r="46"/><circle cx="100" cy="60" r="30"/><circle cx="100" cy="60" r="14"/><path d="M100 60l32-32"/><circle cx="126" cy="44" r="3"/><circle cx="78" cy="78" r="2.5"/>',
 'barras': '<path d="M40 104h120"/><rect x="50" y="76" width="20" height="28"/><rect x="80" y="58" width="20" height="46"/><rect x="110" y="34" width="20" height="70"/><path d="M46 70l34-20 30-22 26-12" stroke-dasharray="2 4"/><circle cx="136" cy="16" r="3"/>',
 'tres': '<rect x="30" y="34" width="40" height="52" rx="4"/><rect x="80" y="26" width="40" height="68" rx="4"/><rect x="130" y="34" width="40" height="52" rx="4"/><path d="M38 46h24M88 40h24M138 46h24" /><path d="M38 56h18M88 52h18M138 56h18" stroke-dasharray="2 3"/>',
 'nos': '<rect x="26" y="44" width="40" height="32" rx="5"/><rect x="134" y="20" width="40" height="30" rx="5"/><rect x="134" y="70" width="40" height="30" rx="5"/><path d="M66 60c30 0 30-25 68-25M66 60c30 0 30 25 68 25" stroke-dasharray="3 4"/><circle cx="66" cy="60" r="3"/>',
 'pino': '<path d="M100 98s-28-24-28-44a28 28 0 0 1 56 0c0 20-28 44-28 44z"/><circle cx="100" cy="54" r="10"/><ellipse cx="100" cy="102" rx="44" ry="8" stroke-dasharray="2 4"/>',
 'sinais': '<circle cx="60" cy="60" r="18"/><circle cx="100" cy="60" r="18"/><circle cx="140" cy="60" r="18"/><path d="M52 60l6 6 10-12M92 60l6 6 10-12M132 60l6 6 10-12"/><path d="M40 92h120" stroke-dasharray="2 4"/>'}
CAL = '<svg viewBox="0 0 24 24"><rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/></svg>'
TAGI = '<svg viewBox="0 0 24 24"><path d="M3 12V4h8l10 10-8 8z"/><circle cx="8" cy="8" r="1.5"/></svg>'
POR = 6
paginas = [ART[i:i + POR] for i in range(0, len(ART), POR)]
nome_pag = lambda n: 'blog.html' if n == 1 else f'blog-{n}.html'
for n, grupo in enumerate(paginas, 1):
    cards = ''.join(f'<a class="bg-c rv d{(i % 3) + 1}" href="{BU}{u}"><div class="img">{manchas(c)}<svg class="art" viewBox="0 0 200 120">{ART_SVG[a]}</svg></div><div class="tx"><span class="meta"><span>{CAL}<time datetime="{iso}">{d}</time></span><span>{TAGI}{cat}</span></span><h3>{t}</h3><span class="ler">Ler mais ›</span></div></a>' for i, (iso, d, cat, t, u, a, c) in enumerate(grupo))
    total = len(paginas)
    ant = f'<a href="{nome_pag(n - 1)}">‹ Anterior</a>' if n > 1 else '<span class="off">‹ Anterior</span>'
    seg = f'<a href="{nome_pag(n + 1)}">Seguinte ›</a>' if n < total else '<span class="off">Seguinte ›</span>'
    nums = ''.join(f'<span class="at">{k}</span>' if k == n else f'<a href="{nome_pag(k)}">{k}</a>' for k in range(1, total + 1))
    pag = f'<nav class="pag" aria-label="Páginas do blog">{ant}{nums}{seg}</nav><p class="pag-info">Página {n} de {total}</p>'
    body = ps('Blog', 'O blog <span class="sub">da Starmountain.</span>', 'Guias práticos sobre automação, websites e visibilidade, para empresas que querem perder menos tempo e ser encontradas.', '', 'Artigos')
    body += f'<section class="pcorpo"><div class="wrap"><div class="bg">{cards}</div>{pag}</div></section>'
    body += fc()
    titulo = 'Blog · Starmountain Flash' if n == 1 else f'Blog · página {n} · Starmountain Flash'
    page(nome_pag(n), titulo, 'Guias práticos sobre automação, websites e visibilidade no Google e nas respostas de IA.', 'blog.html', body)

# ---------- 404 ----------
body = f'''<section class="hero"><div class="hero-caixa erro" style="padding:80px 24px"><div><b>404</b><h1 class="serif" style="font-size:40px;margin-top:10px">Esta página não existe.</h1><p class="lead" style="margin:16px auto 0;text-align:center">Pode ter mudado de sítio. Comece pela página inicial ou veja os métodos.</p><div class="hero-ctas" style="justify-content:center"><a class="btn btn-esc" href="index.html">Página inicial {SETA}</a><a class="btn btn-cla" href="starmap.html">Ver o StarMap</a></div></div></div></section>'''
page('404.html', 'Página não encontrada · Starmountain Flash', 'Página não encontrada.', '', body)

# ---------- Reunião (link da bio: starmountainflash.pt/reuniao) ----------
# Agenda de marcações do Google Calendar embutida. EMBED = link de "Incorporar no site"
# (Google Calendar > agenda de marcações > Partilhar > Website embed), termina em ?gv=true.
EMBED = "https://calendar.google.com/calendar/appointments/schedules/AcZssZ2_Xm_mEK2zFKX8judtOJMeHY_t01XHNluws3LiaRvQ5w-b0hhfYpc_uOl7ubcct4MJroG47kk3?gv=true"
body = ps('Reunião', 'Escolha o dia <span class="sub">e a hora.</span>', '30 minutos, online. Conversamos sobre a empresa e as tarefas que mais pesam à equipa, e sai a saber por onde faz sentido começar.', '', 'Agenda')
body += f'''<section class="pcorpo reuniao"><div class="wrap">
  <div class="agenda rv d1"><iframe src="{EMBED}" title="Marcar reunião com a Starmountain Flash" loading="lazy"></iframe></div>
  <p class="agenda-nota rv">A agenda não abre? <a href="{BOOK}" target="_blank" rel="noopener">Marque aqui, numa página nova</a>, ou fale pelo <a href="https://wa.me/351937800553">WhatsApp</a>.</p>
</div></section>
'''
page('reuniao.html', 'Agendar reunião · Starmountain Flash', 'Marque uma reunião de 30 minutos, online, com a Starmountain Flash.', 'contacto.html', body, '<meta name="robots" content="noindex, follow">')
