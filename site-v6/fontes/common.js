(() => {
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches
  const EN = (document.documentElement.lang || '').startsWith('en'), LOC = EN ? 'en-GB' : 'pt-PT'
  const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)]
  let lenis = null
  if (window.Lenis && !RM) { lenis = new Lenis({ duration: 1.1, easing: t => 1 - Math.pow(1 - t, 3) }); const raf = t => { lenis.raf(t); requestAnimationFrame(raf) }; requestAnimationFrame(raf) }

  // menu telemóvel
  const painel = $('#painel'), fecha = () => painel && painel.classList.remove('aberto')
  $('#btnMenu') && ($('#btnMenu').onclick = () => painel.classList.add('aberto'))
  $('#fecharMenu') && ($('#fecharMenu').onclick = fecha)
  // menu métodos (toque)
  const dd = $('.nav-dd')
  if (dd) { dd.querySelector('button').addEventListener('click', e => { e.stopPropagation(); dd.classList.toggle('aberto') }); addEventListener('click', () => dd.classList.remove('aberto')) }
  // âncoras na mesma página
  $$('a[href^="#"]').forEach(a => a.addEventListener('click', e => { const id = a.getAttribute('href'); if (id.length < 2) return; const el = $(id); if (!el) return; e.preventDefault(); fecha(); lenis ? lenis.scrollTo(el, { offset: -70 }) : el.scrollIntoView({ behavior: 'smooth' }) }))
  addEventListener('scroll', () => { const n = $('#nav'); n && n.classList.toggle('sombra', scrollY > 40) }, { passive: true })

  // revelação
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target) } }), { threshold: .12 })
  $$('.rv').forEach(el => io.observe(el))

  // título palavra a palavra
  $$('[data-pal]').forEach(h => { let k = 0
    const parte = n => [...n.childNodes].forEach(c => { if (c.nodeType === 3) { const f = document.createDocumentFragment(); c.textContent.split(/(\s+)/).forEach(t => { if (!t) return; if (/^\s+$/.test(t)) f.append(t); else { const s = document.createElement('span'); s.className = 'pal'; s.style.animationDelay = (.1 + k++ * .07) + 's'; s.textContent = t; f.append(s) } }); c.replaceWith(f) } else if (c.nodeType === 1) parte(c) })
    parte(h) })

  // palcos que crescem ligeiramente com o scroll
  $$('[data-cresce]').forEach(hp => { hp.style.transform = 'scale(.96)'; addEventListener('scroll', () => { const p = Math.min(1, scrollY / 600); hp.style.transform = `scale(${(0.96 + p * .04).toFixed(3)})` }, { passive: true }) })

  // registos a entrar (painel StarMap)
  const lin = $('#linhas')
  if (lin) {
    const L = EN ? [['Copy candidates into Excel','duplicate',45],['Answer an information request','repeated',12],['Book an interview by email','repeated',18],['Update the orders sheet','manual',35],['Send a standard quote','repeated',20],['Enter invoices in the software','duplicate',40],['Prepare the weekly report','manual',60]] : [['Copiar candidatos para o Excel','duplicado',45],['Responder a pedido de informação','repetido',12],['Marcar entrevista por email','repetido',18],['Atualizar mapa de encomendas','manual',35],['Enviar orçamento base','repetido',20],['Lançar faturas no programa','duplicado',40],['Preparar relatório semanal','manual',60]]
    let i = 0, tot = 31 * 60, n = 24
    const set = (id, v) => { const e = $(id); if (e) e.textContent = v }
    const add = anim => { const [t, c, m] = L[i++ % L.length]; const d = document.createElement('div'); d.className = 'tl' + (anim ? ' novo' : ''); d.innerHTML = `<span>${t}</span><span class="c">${c}</span><span>${m} min</span>`; lin.prepend(d); while (lin.children.length > 6) lin.lastChild.remove()
      if (anim) { tot += m; n++; set('#kH', Math.floor(tot / 60) + ' h'); set('#kT', n); set('#nReg', n) } }
    for (let j = 0; j < 6; j++) add(false)
    if (!RM) setInterval(() => { if (!document.hidden && lin.getBoundingClientRect().bottom > 0 && lin.getBoundingClientRect().top < innerHeight) add(true) }, 2600)
  }

  // notificações em cascata
  $$('.notifs').forEach(box => { const nio = new IntersectionObserver(([e]) => { if (!e.isIntersecting) return; box.querySelectorAll('.notif').forEach((el, j) => setTimeout(() => el.classList.add('on'), 200 + j * 450)); nio.disconnect() }, { threshold: .4 }); nio.observe(box) })

  // frase acesa ao scroll
  $$('[data-scrub]').forEach(el => {
    el.innerHTML = el.textContent.split(/(\s+)/).map(t => /^\s+$/.test(t) ? t : `<span class="w">${t}</span>`).join(''); const ws = [...el.querySelectorAll('.w')]
    const upd = () => { const r = el.getBoundingClientRect(), p = Math.min(1, Math.max(0, (innerHeight * .88 - r.top) / (innerHeight * .5))), m = Math.round(p * ws.length); ws.forEach((w, j) => w.style.opacity = j < m ? 1 : .15) }
    addEventListener('scroll', upd, { passive: true }); upd()
  })

  // calculadora
  const iP = $('#iP'), iH = $('#iH'), iC = $('#iC')
  if (iP && iH && iC) {
    let cur = { h: 0, f: 0, e: 0 }, alvo = { ...cur }, an = 0
    const nf = v => Math.round(v).toLocaleString(LOC)
    const pinta = el => el.style.setProperty('--p', ((el.value - el.min) / (el.max - el.min) * 100) + '%')
    const passo = () => { let fim = true; for (const k of ['h', 'f', 'e']) { const d = alvo[k] - cur[k]; if (Math.abs(d) > (k === 'f' ? .005 : .5)) { cur[k] += d * .14; fim = false } else cur[k] = alvo[k] }
      $('#rH').textContent = nf(cur.h); $('#rF').textContent = cur.f.toLocaleString(LOC, { minimumFractionDigits: 1, maximumFractionDigits: 1 }); $('#rE').textContent = nf(cur.e) + ' €'; an = fim ? 0 : requestAnimationFrame(passo) }
    const calc = () => { const p = +iP.value, h = +iH.value, c = +iC.value; $('#oP').textContent = p; $('#oH').textContent = (EN ? String(h) : String(h).replace('.', ',')) + ' h'; $('#oC').textContent = c + ' €'; [iP, iH, iC].forEach(pinta)
      const hr = p * h * 220; alvo = { h: hr, f: hr / 1760, e: hr * c }; if (!an) an = requestAnimationFrame(passo) }
    ;[iP, iH, iC].forEach(el => { el.addEventListener('input', calc); pinta(el) })
    const cio = new IntersectionObserver(([e]) => { if (e.isIntersecting) { calc(); cio.disconnect() } }, { threshold: .3 }); cio.observe(iP.closest('section'))
  }

  // painel fixo com cartões que trocam
  $$('[data-trocas]').forEach(bloco => {
    const trocas = [...bloco.querySelectorAll('.troca')], passos = [...bloco.querySelectorAll('.passo')]
    const pio = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { const n = +e.target.dataset.passo; trocas.forEach((t, j) => t.classList.toggle('on', j === n)); if (n === 0) escreve() } }), { rootMargin: '-45% 0px -45% 0px' })
    passos.forEach(p => pio.observe(p))
  })
  let aEscrever = false
  function escreve() { const a = $('#tw1'), b = $('#tw2'); if (!a || !b) return
    const t1 = 'Copiar os candidatos novos do email para o Excel', t2 = '45 minutos'
    if (RM) { a.textContent = t1; b.textContent = t2; return } if (aEscrever) return; aEscrever = true
    a.textContent = ''; b.textContent = ''; a.classList.add('cur'); b.classList.remove('cur')
    let j = 0; const s1 = setInterval(() => { a.textContent = t1.slice(0, ++j); if (j >= t1.length) { clearInterval(s1); a.classList.remove('cur'); b.classList.add('cur'); let q = 0; const s2 = setInterval(() => { b.textContent = t2.slice(0, ++q); if (q >= t2.length) { clearInterval(s2); setTimeout(() => { aEscrever = false }, 2500) } }, 70) } }, 38) }
  escreve()

  // fases que se acendem ao scroll
  $$('.fases').forEach(f => { const its = [...f.querySelectorAll('.fase')]
    const upd = () => { its.forEach(it => { const r = it.getBoundingClientRect(); it.classList.toggle('viva', r.top < innerHeight * .62) }); const ult = its.filter(i => i.classList.contains('viva')).length; f.style.setProperty('--prog', (ult / its.length * 100) + '%') }
    addEventListener('scroll', upd, { passive: true }); upd() })

  // telemóvel: copia cada cartão do método para debaixo do respetivo passo
  if (matchMedia('(max-width:980px)').matches) {
    $$('[data-trocas]').forEach(bloco => { const cartoes = [...bloco.querySelectorAll('.troca')]
      bloco.querySelectorAll('.passo').forEach((p, i) => { const c = cartoes[i]; if (!c) return
        const cl = c.cloneNode(true); cl.querySelectorAll('[id]').forEach(e => e.removeAttribute('id')); cl.classList.add('on')
        cl.querySelectorAll('.f-in.cur').forEach(e => e.classList.remove('cur'))
        if (i === 0) { const ins = cl.querySelectorAll('.f-in'); if (ins[0]) ins[0].textContent = 'Copiar os candidatos novos do email para o Excel'; if (ins[1]) ins[1].textContent = '45 minutos' }
        const w = document.createElement('div'); w.className = 'passo-ui rv'; const m = bloco.querySelector('.met-palco .manchas'); if (m) w.appendChild(m.cloneNode(true)); w.appendChild(cl)
        const btn = p.querySelector('.btn'); btn ? p.insertBefore(w, btn) : p.appendChild(w); io.observe(w) }) })
  }
  // menu lateral das páginas de métodos
  const fn = $$('.feat-nav a')
  if (fn.length) { const io2 = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) fn.forEach(a => a.classList.toggle('at', a.getAttribute('href') === '#' + e.target.id)) }), { rootMargin: '-40% 0px -55% 0px' }); $$('.fb').forEach(b => io2.observe(b)) }
  // separador de preços
  $$('.sep button').forEach(b => b.addEventListener('click', () => { $$('.sep button').forEach(x => x.classList.toggle('at', x === b)); $$('.planos').forEach(p => p.classList.toggle('at', p.id === b.dataset.alvo)) }))
  // pesquisa de ferramentas
  const bq = $('#buscaFe')
  if (bq) bq.addEventListener('input', () => { const q = bq.value.toLowerCase().trim(); $$('.fe').forEach(f => f.classList.toggle('escondido', q && !f.textContent.toLowerCase().includes(q))) })
  // filtros do blog
  $$('.bl-filt button').forEach(b => b.addEventListener('click', () => { $$('.bl-filt button').forEach(x => x.classList.toggle('at', x === b)); const c = b.dataset.cat; $$('.bl-l').forEach(l => l.classList.toggle('escondido', c !== 'todos' && l.dataset.cat !== c)) }))
  // formulários: envio para /api/lead (o mesmo endpoint do site anterior)
  $$('form[data-form]').forEach(fm => fm.addEventListener('submit', async e => {
    e.preventDefault()
    const v = n => (fm.querySelector(`[name="${n}"]`) || {}).value || ''
    const btn = fm.querySelector('button[type=submit]'), ok = fm.querySelector('.enviado')
    let err = fm.querySelector('.f-erro'); if (!err) { err = document.createElement('p'); err.className = 'f-erro'; err.setAttribute('role', 'alert'); (ok ? ok.parentNode : fm).insertBefore(err, ok || null) }
    err.textContent = ''; if (btn) { btn.disabled = true; btn.dataset.t = btn.innerHTML; btn.textContent = EN ? 'Sending…' : 'A enviar…' }
    let orig = (EN ? 'Form ' : 'Formulário ') + location.pathname
    try { const o = JSON.parse(sessionStorage.getItem('smf-orig') || '{}'); if (o.e && o.e !== location.pathname) orig += ' · entrada ' + o.e; if (o.u) orig += ' · utm ' + o.u; else if (o.r) orig += ' · ref ' + o.r } catch (x) {}
    const body = { nome: v('nome'), empresa: v('empresa'), email: v('email'), telefone: v('telefone'), servico: v('servico').slice(0, 60), mensagem: v('mensagem'), origem: orig.slice(0, 120), website: v('website') }
    let sucesso = false
    try { const r = await fetch('/api/lead', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) }); sucesso = r.ok } catch (x) {}
    if (btn) { btn.disabled = false; btn.innerHTML = btn.dataset.t }
    if (sucesso) {
      fm.querySelectorAll('input:not([type=hidden]),textarea').forEach(i => { i.value = '' }); fm.querySelectorAll('select').forEach(s => { s.selectedIndex = 0 })
      if (ok) ok.style.display = 'block'
      try { if (window.gtag) gtag('event', 'generate_lead', { servico: body.servico || 'Geral' }); if (window.fbq) fbq('track', 'Lead', { content_name: body.servico || 'Geral' }) } catch (x) {}
    } else err.textContent = EN ? 'The request could not be sent. Please try again or write to geral@starmountainflash.pt.' : 'Não foi possível enviar o pedido. Tente outra vez ou escreva para geral@starmountainflash.pt.'
  }))
})()

// índice do artigo: realça a secção atual e fecha no telemóvel ao escolher
;
(() => {
  const tl = [...document.querySelectorAll('.ac-toc nav a')];
  if (!tl.length) return;
  const hs = tl.map(a => document.getElementById(decodeURIComponent(a.hash.slice(1))));
  const marca = () => { let k = 0; hs.forEach((h, i) => { if (h && h.getBoundingClientRect().top < 160) k = i; }); tl.forEach((a, i) => a.classList.toggle('at', i === k)); };
  addEventListener('scroll', marca, { passive: true }); marca();
  const d = document.querySelector('.ac-toc details');
  if (matchMedia('(max-width:900px)').matches) d.removeAttribute('open');
  tl.forEach(a => a.addEventListener('click', () => { if (matchMedia('(max-width:900px)').matches) d.removeAttribute('open'); }));
  const s = d.querySelector('summary');
  s.addEventListener('click', e => { if (!matchMedia('(max-width:900px)').matches) e.preventDefault(); });
})();
;
// formulário da análise gratuita (o envio é feito pelo sfLp da medição)
document.querySelectorAll('form[data-go]').forEach(f => f.addEventListener('submit', e => { e.preventDefault(); if (!f.checkValidity()) { f.reportValidity(); return } if (window.sfLp) { window.sfLp(f); return } location.href = f.dataset.go }));
;
// 404 em inglês quando o endereço começa por /en
if (document.querySelector('[data-en]') && location.pathname.startsWith('/en')) { document.documentElement.lang = 'en'; document.title = 'Page not found · Starmountain Flash'; document.querySelectorAll('[data-en]').forEach(e => { e.textContent = e.dataset.en }) }
;
// marcação da reunião (landing de anúncios): regista o clique como conversão
document.querySelectorAll('a.lp-marcar').forEach(a => a.addEventListener('click', () => { try { window.fbq && fbq('track', 'Schedule'); window.gtag && gtag('event', 'agendar_reuniao'); window.plausible && plausible('Agendar reuniao') } catch (e) {} }));
;
document.querySelectorAll('a.lp-wa').forEach(a => a.addEventListener('click', () => { try { window.fbq && fbq('track', 'Contact'); window.gtag && gtag('event', 'whatsapp_reuniao'); window.plausible && plausible('WhatsApp reuniao') } catch (e) {} }));
