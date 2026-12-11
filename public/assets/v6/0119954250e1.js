!function(t,i){"object"==typeof exports&&"undefined"!=typeof module?module.exports=i():"function"==typeof define&&define.amd?define(i):(t="undefined"!=typeof globalThis?globalThis:t||self).Lenis=i()}(this,(function(){"use strict";function clamp(t,i,e){return Math.max(t,Math.min(i,e))}class Animate{constructor(){this.isRunning=!1,this.value=0,this.from=0,this.to=0,this.currentTime=0}advance(t){var i;if(!this.isRunning)return;let e=!1;if(this.duration&&this.easing){this.currentTime+=t;const i=clamp(0,this.currentTime/this.duration,1);e=i>=1;const s=e?1:this.easing(i);this.value=this.from+(this.to-this.from)*s}else this.lerp?(this.value=function damp(t,i,e,s){return function lerp(t,i,e){return(1-e)*t+e*i}(t,i,1-Math.exp(-e*s))}(this.value,this.to,60*this.lerp,t),Math.round(this.value)===this.to&&(this.value=this.to,e=!0)):(this.value=this.to,e=!0);e&&this.stop(),null===(i=this.onUpdate)||void 0===i||i.call(this,this.value,e)}stop(){this.isRunning=!1}fromTo(t,i,{lerp:e,duration:s,easing:o,onStart:n,onUpdate:l}){this.from=this.value=t,this.to=i,this.lerp=e,this.duration=s,this.easing=o,this.currentTime=0,this.isRunning=!0,null==n||n(),this.onUpdate=l}}class Dimensions{constructor(t,i,{autoResize:e=!0,debounce:s=250}={}){this.wrapper=t,this.content=i,this.width=0,this.height=0,this.scrollHeight=0,this.scrollWidth=0,this.resize=()=>{this.onWrapperResize(),this.onContentResize()},this.onWrapperResize=()=>{this.wrapper instanceof Window?(this.width=window.innerWidth,this.height=window.innerHeight):(this.width=this.wrapper.clientWidth,this.height=this.wrapper.clientHeight)},this.onContentResize=()=>{this.wrapper instanceof Window?(this.scrollHeight=this.content.scrollHeight,this.scrollWidth=this.content.scrollWidth):(this.scrollHeight=this.wrapper.scrollHeight,this.scrollWidth=this.wrapper.scrollWidth)},e&&(this.debouncedResize=function debounce(t,i){let e;return function(...s){let o=this;clearTimeout(e),e=setTimeout((()=>{e=void 0,t.apply(o,s)}),i)}}(this.resize,s),this.wrapper instanceof Window?window.addEventListener("resize",this.debouncedResize,!1):(this.wrapperResizeObserver=new ResizeObserver(this.debouncedResize),this.wrapperResizeObserver.observe(this.wrapper)),this.contentResizeObserver=new ResizeObserver(this.debouncedResize),this.contentResizeObserver.observe(this.content)),this.resize()}destroy(){var t,i;null===(t=this.wrapperResizeObserver)||void 0===t||t.disconnect(),null===(i=this.contentResizeObserver)||void 0===i||i.disconnect(),this.wrapper===window&&this.debouncedResize&&window.removeEventListener("resize",this.debouncedResize,!1)}get limit(){return{x:this.scrollWidth-this.width,y:this.scrollHeight-this.height}}}class Emitter{constructor(){this.events={}}emit(t,...i){var e;let s=this.events[t]||[];for(let t=0,o=s.length;t<o;t++)null===(e=s[t])||void 0===e||e.call(s,...i)}on(t,i){var e;return(null===(e=this.events[t])||void 0===e?void 0:e.push(i))||(this.events[t]=[i]),()=>{var e;this.events[t]=null===(e=this.events[t])||void 0===e?void 0:e.filter((t=>i!==t))}}off(t,i){var e;this.events[t]=null===(e=this.events[t])||void 0===e?void 0:e.filter((t=>i!==t))}destroy(){this.events={}}}const t=100/6,i={passive:!1};class VirtualScroll{constructor(e,s={wheelMultiplier:1,touchMultiplier:1}){this.element=e,this.options=s,this.touchStart={x:0,y:0},this.lastDelta={x:0,y:0},this.window={width:0,height:0},this.emitter=new Emitter,this.onTouchStart=t=>{const{clientX:i,clientY:e}=t.targetTouches?t.targetTouches[0]:t;this.touchStart.x=i,this.touchStart.y=e,this.lastDelta={x:0,y:0},this.emitter.emit("scroll",{deltaX:0,deltaY:0,event:t})},this.onTouchMove=t=>{const{clientX:i,clientY:e}=t.targetTouches?t.targetTouches[0]:t,s=-(i-this.touchStart.x)*this.options.touchMultiplier,o=-(e-this.touchStart.y)*this.options.touchMultiplier;this.touchStart.x=i,this.touchStart.y=e,this.lastDelta={x:s,y:o},this.emitter.emit("scroll",{deltaX:s,deltaY:o,event:t})},this.onTouchEnd=t=>{this.emitter.emit("scroll",{deltaX:this.lastDelta.x,deltaY:this.lastDelta.y,event:t})},this.onWheel=i=>{let{deltaX:e,deltaY:s,deltaMode:o}=i;e*=1===o?t:2===o?this.window.width:1,s*=1===o?t:2===o?this.window.height:1,e*=this.options.wheelMultiplier,s*=this.options.wheelMultiplier,this.emitter.emit("scroll",{deltaX:e,deltaY:s,event:i})},this.onWindowResize=()=>{this.window={width:window.innerWidth,height:window.innerHeight}},window.addEventListener("resize",this.onWindowResize,!1),this.onWindowResize(),this.element.addEventListener("wheel",this.onWheel,i),this.element.addEventListener("touchstart",this.onTouchStart,i),this.element.addEventListener("touchmove",this.onTouchMove,i),this.element.addEventListener("touchend",this.onTouchEnd,i)}on(t,i){return this.emitter.on(t,i)}destroy(){this.emitter.destroy(),window.removeEventListener("resize",this.onWindowResize,!1),this.element.removeEventListener("wheel",this.onWheel,i),this.element.removeEventListener("touchstart",this.onTouchStart,i),this.element.removeEventListener("touchmove",this.onTouchMove,i),this.element.removeEventListener("touchend",this.onTouchEnd,i)}}return class Lenis{constructor({wrapper:t=window,content:i=document.documentElement,eventsTarget:e=t,smoothWheel:s=!0,syncTouch:o=!1,syncTouchLerp:n=.075,touchInertiaMultiplier:l=35,duration:r,easing:h=(t=>Math.min(1,1.001-Math.pow(2,-10*t))),lerp:a=.1,infinite:c=!1,orientation:u="vertical",gestureOrientation:d="vertical",touchMultiplier:p=1,wheelMultiplier:m=1,autoResize:v=!0,prevent:g,virtualScroll:S,__experimental__naiveDimensions:w=!1}={}){this._isScrolling=!1,this._isStopped=!1,this._isLocked=!1,this._preventNextNativeScrollEvent=!1,this._resetVelocityTimeout=null,this.time=0,this.userData={},this.lastVelocity=0,this.velocity=0,this.direction=0,this.animate=new Animate,this.emitter=new Emitter,this.onPointerDown=t=>{1===t.button&&this.reset()},this.onVirtualScroll=t=>{if("function"==typeof this.options.virtualScroll&&!1===this.options.virtualScroll(t))return;const{deltaX:i,deltaY:e,event:s}=t;if(this.emitter.emit("virtual-scroll",{deltaX:i,deltaY:e,event:s}),s.ctrlKey)return;const o=s.type.includes("touch"),n=s.type.includes("wheel");this.isTouching="touchstart"===s.type||"touchmove"===s.type;if(this.options.syncTouch&&o&&"touchstart"===s.type&&!this.isStopped&&!this.isLocked)return void this.reset();const l=0===i&&0===e,r="vertical"===this.options.gestureOrientation&&0===e||"horizontal"===this.options.gestureOrientation&&0===i;if(l||r)return;let h=s.composedPath();h=h.slice(0,h.indexOf(this.rootElement));const a=this.options.prevent;if(h.find((t=>{var i,e,s,l,r;return t instanceof HTMLElement&&("function"==typeof a&&(null==a?void 0:a(t))||(null===(i=t.hasAttribute)||void 0===i?void 0:i.call(t,"data-lenis-prevent"))||o&&(null===(e=t.hasAttribute)||void 0===e?void 0:e.call(t,"data-lenis-prevent-touch"))||n&&(null===(s=t.hasAttribute)||void 0===s?void 0:s.call(t,"data-lenis-prevent-wheel"))||(null===(l=t.classList)||void 0===l?void 0:l.contains("lenis"))&&!(null===(r=t.classList)||void 0===r?void 0:r.contains("lenis-stopped")))})))return;if(this.isStopped||this.isLocked)return void s.preventDefault();if(!(this.options.syncTouch&&o||this.options.smoothWheel&&n))return this.isScrolling="native",void this.animate.stop();s.preventDefault();let c=e;"both"===this.options.gestureOrientation?c=Math.abs(e)>Math.abs(i)?e:i:"horizontal"===this.options.gestureOrientation&&(c=i);const u=o&&this.options.syncTouch,d=o&&"touchend"===s.type&&Math.abs(c)>5;d&&(c=this.velocity*this.options.touchInertiaMultiplier),this.scrollTo(this.targetScroll+c,Object.assign({programmatic:!1},u?{lerp:d?this.options.syncTouchLerp:1}:{lerp:this.options.lerp,duration:this.options.duration,easing:this.options.easing}))},this.onNativeScroll=()=>{if(null!==this._resetVelocityTimeout&&(clearTimeout(this._resetVelocityTimeout),this._resetVelocityTimeout=null),this._preventNextNativeScrollEvent)this._preventNextNativeScrollEvent=!1;else if(!1===this.isScrolling||"native"===this.isScrolling){const t=this.animatedScroll;this.animatedScroll=this.targetScroll=this.actualScroll,this.lastVelocity=this.velocity,this.velocity=this.animatedScroll-t,this.direction=Math.sign(this.animatedScroll-t),this.isScrolling="native",this.emit(),0!==this.velocity&&(this._resetVelocityTimeout=setTimeout((()=>{this.lastVelocity=this.velocity,this.velocity=0,this.isScrolling=!1,this.emit()}),400))}},window.lenisVersion="1.1.13",t&&t!==document.documentElement&&t!==document.body||(t=window),this.options={wrapper:t,content:i,eventsTarget:e,smoothWheel:s,syncTouch:o,syncTouchLerp:n,touchInertiaMultiplier:l,duration:r,easing:h,lerp:a,infinite:c,gestureOrientation:d,orientation:u,touchMultiplier:p,wheelMultiplier:m,autoResize:v,prevent:g,virtualScroll:S,__experimental__naiveDimensions:w},this.dimensions=new Dimensions(t,i,{autoResize:v}),this.updateClassName(),this.targetScroll=this.animatedScroll=this.actualScroll,this.options.wrapper.addEventListener("scroll",this.onNativeScroll,!1),this.options.wrapper.addEventListener("pointerdown",this.onPointerDown,!1),this.virtualScroll=new VirtualScroll(e,{touchMultiplier:p,wheelMultiplier:m}),this.virtualScroll.on("scroll",this.onVirtualScroll)}destroy(){this.emitter.destroy(),this.options.wrapper.removeEventListener("scroll",this.onNativeScroll,!1),this.options.wrapper.removeEventListener("pointerdown",this.onPointerDown,!1),this.virtualScroll.destroy(),this.dimensions.destroy(),this.cleanUpClassName()}on(t,i){return this.emitter.on(t,i)}off(t,i){return this.emitter.off(t,i)}setScroll(t){this.isHorizontal?this.rootElement.scrollLeft=t:this.rootElement.scrollTop=t}resize(){this.dimensions.resize(),this.animatedScroll=this.targetScroll=this.actualScroll,this.emit()}emit(){this.emitter.emit("scroll",this)}reset(){this.isLocked=!1,this.isScrolling=!1,this.animatedScroll=this.targetScroll=this.actualScroll,this.lastVelocity=this.velocity=0,this.animate.stop()}start(){this.isStopped&&(this.isStopped=!1,this.reset())}stop(){this.isStopped||(this.isStopped=!0,this.animate.stop(),this.reset())}raf(t){const i=t-(this.time||t);this.time=t,this.animate.advance(.001*i)}scrollTo(t,{offset:i=0,immediate:e=!1,lock:s=!1,duration:o=this.options.duration,easing:n=this.options.easing,lerp:l=this.options.lerp,onStart:r,onComplete:h,force:a=!1,programmatic:c=!0,userData:u}={}){if(!this.isStopped&&!this.isLocked||a){if("string"==typeof t&&["top","left","start"].includes(t))t=0;else if("string"==typeof t&&["bottom","right","end"].includes(t))t=this.limit;else{let e;if("string"==typeof t?e=document.querySelector(t):t instanceof HTMLElement&&(null==t?void 0:t.nodeType)&&(e=t),e){if(this.options.wrapper!==window){const t=this.rootElement.getBoundingClientRect();i-=this.isHorizontal?t.left:t.top}const s=e.getBoundingClientRect();t=(this.isHorizontal?s.left:s.top)+this.animatedScroll}}if("number"==typeof t){if(t+=i,t=Math.round(t),this.options.infinite?c&&(this.targetScroll=this.animatedScroll=this.scroll):t=clamp(0,t,this.limit),t===this.targetScroll)return null==r||r(this),void(null==h||h(this));if(this.userData=null!=u?u:{},e)return this.animatedScroll=this.targetScroll=t,this.setScroll(this.scroll),this.reset(),this.preventNextNativeScrollEvent(),this.emit(),null==h||h(this),void(this.userData={});c||(this.targetScroll=t),this.animate.fromTo(this.animatedScroll,t,{duration:o,easing:n,lerp:l,onStart:()=>{s&&(this.isLocked=!0),this.isScrolling="smooth",null==r||r(this)},onUpdate:(t,i)=>{this.isScrolling="smooth",this.lastVelocity=this.velocity,this.velocity=t-this.animatedScroll,this.direction=Math.sign(this.velocity),this.animatedScroll=t,this.setScroll(this.scroll),c&&(this.targetScroll=t),i||this.emit(),i&&(this.reset(),this.emit(),null==h||h(this),this.userData={},this.preventNextNativeScrollEvent())}})}}}preventNextNativeScrollEvent(){this._preventNextNativeScrollEvent=!0,requestAnimationFrame((()=>{this._preventNextNativeScrollEvent=!1}))}get rootElement(){return this.options.wrapper===window?document.documentElement:this.options.wrapper}get limit(){return this.options.__experimental__naiveDimensions?this.isHorizontal?this.rootElement.scrollWidth-this.rootElement.clientWidth:this.rootElement.scrollHeight-this.rootElement.clientHeight:this.dimensions.limit[this.isHorizontal?"x":"y"]}get isHorizontal(){return"horizontal"===this.options.orientation}get actualScroll(){return this.isHorizontal?this.rootElement.scrollLeft:this.rootElement.scrollTop}get scroll(){return this.options.infinite?function modulo(t,i){return(t%i+i)%i}(this.animatedScroll,this.limit):this.animatedScroll}get progress(){return 0===this.limit?1:this.scroll/this.limit}get isScrolling(){return this._isScrolling}set isScrolling(t){this._isScrolling!==t&&(this._isScrolling=t,this.updateClassName())}get isStopped(){return this._isStopped}set isStopped(t){this._isStopped!==t&&(this._isStopped=t,this.updateClassName())}get isLocked(){return this._isLocked}set isLocked(t){this._isLocked!==t&&(this._isLocked=t,this.updateClassName())}get isSmooth(){return"smooth"===this.isScrolling}get className(){let t="lenis";return this.isStopped&&(t+=" lenis-stopped"),this.isLocked&&(t+=" lenis-locked"),this.isScrolling&&(t+=" lenis-scrolling"),"smooth"===this.isScrolling&&(t+=" lenis-smooth"),t}updateClassName(){this.cleanUpClassName(),this.rootElement.className=`${this.rootElement.className} ${this.className}`.trim()}cleanUpClassName(){this.rootElement.className=this.rootElement.className.replace(/lenis(-\w+)?/g,"").trim()}}}));
//# sourceMappingURL=lenis.min.js.map
;
/* Starmountain Flash · consentimento, medição e envio de formulários (site v5). */
(function () {
  var D = document, EN = (D.documentElement.lang || '').indexOf('en') === 0;
  var GA = 'G-NSBV4CEZNF', CLARITY = 'zirtxh4z0q', PIXEL = '1379397673888561', KEY = 'smf-consent';
  var T = EN ? {
    t: 'A quick question about cookies.',
    p: 'I would like to measure visits (Google Analytics and Microsoft Clarity) and, for advertising, use the Meta Pixel. Only with your permission. The site works the same if you decline. Details in the ',
    pl: 'cookie policy', all: 'Accept all', no: 'Decline', pick: 'Choose', save: 'Save choice',
    m: 'Measurement', md: 'Google Analytics and Microsoft Clarity: which pages are useful and where visits come from.',
    k: 'Marketing', kd: 'Meta Pixel: measuring Facebook and Instagram ads.',
    err: 'The request could not be sent. Please try again or write to geral@starmountainflash.pt.', href: '/en/cookies'
  } : {
    t: 'Um pedido rápido sobre cookies.',
    p: 'Gostava de medir as visitas (Google Analytics e Microsoft Clarity) e, para publicidade, usar o Pixel da Meta. Só com a sua autorização. O site funciona na mesma se recusar. Detalhes na ',
    pl: 'política de cookies', all: 'Aceitar tudo', no: 'Recusar', pick: 'Escolher', save: 'Guardar escolha',
    m: 'Medição', md: 'Google Analytics e Microsoft Clarity: que páginas são úteis e de onde chegam as visitas.',
    k: 'Marketing', kd: 'Pixel da Meta: medir os anúncios no Facebook e no Instagram.',
    err: 'Não foi possível enviar o pedido. Tente outra vez ou escreva para geral@starmountainflash.pt.', href: '/cookies'
  };

  /* ---------- origem da visita (só nesta sessão, para juntar ao pedido) ---------- */
  var ORIG = 'smf-orig';
  try {
    if (!sessionStorage.getItem(ORIG)) {
      var q = new URLSearchParams(location.search), ref = '';
      try { ref = D.referrer ? new URL(D.referrer).hostname.replace(/^www\./, '') : ''; } catch (e) {}
      if (ref === location.hostname.replace(/^www\./, '')) ref = '';
      var utm = [q.get('utm_source'), q.get('utm_medium'), q.get('utm_campaign')].filter(Boolean).join('/');
      sessionStorage.setItem(ORIG, JSON.stringify({ e: location.pathname, u: utm, r: ref || (q.get('de') ? 'de=' + q.get('de') : '') }));
    }
  } catch (e) {}
  function origem(tipo) {
    var o = {}; try { o = JSON.parse(sessionStorage.getItem(ORIG) || '{}'); } catch (e) {}
    var s = [tipo + ' ' + location.pathname, o.e && o.e !== location.pathname ? 'entrada ' + o.e : '', o.u ? 'utm ' + o.u : '', o.r ? 'ref ' + o.r : (o.u ? '' : 'direto')];
    return s.filter(Boolean).join(' · ').replace(/[^\w\-\/\.\s·=áéíóúãõçÁÉÍÓÚ]/g, '').slice(0, 120);
  }

  /* ---------- consentimento ---------- */
  var c = null; try { c = JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) {}
  var loaded = { m: false, k: false };
  function load(src) { var s = D.createElement('script'); s.async = true; s.src = src; D.head.appendChild(s); }
  // só mede no domínio real (pré-visualizações do Netlify e testes não contam)
  var PROD = /(^|\.)starmountainflash\.pt$/.test(location.hostname);
  function apply() {
    if (!c || !PROD) return;
    if (c.m && !loaded.m) {
      loaded.m = true;
      window.dataLayer = window.dataLayer || []; window.gtag = function () { dataLayer.push(arguments); };
      gtag('js', new Date()); gtag('config', GA);
      load('https://www.googletagmanager.com/gtag/js?id=' + GA);
      (function (c2, l, a, r, i) { c2[a] = c2[a] || function () { (c2[a].q = c2[a].q || []).push(arguments); }; var t = l.createElement(r); t.async = 1; t.src = 'https://www.clarity.ms/tag/' + i; l.head.appendChild(t); })(window, D, 'clarity', 'script', CLARITY);
      try { window.clarity('consent'); } catch (e) {}
    }
    if (c.k && !loaded.k) {
      loaded.k = true;
      (function (f, b, e, v, n) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); }; if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = []; load(v); })(window, D, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
      fbq('init', PIXEL); fbq('track', 'PageView');
    }
  }
  function save(m, k) {
    var was = c; c = { m: !!m, k: !!k, d: new Date().toISOString().slice(0, 10) };
    try { localStorage.setItem(KEY, JSON.stringify(c)); } catch (e) {}
    hide();
    if (was && ((was.m && !c.m) || (was.k && !c.k))) { location.reload(); return; }
    apply();
  }
  var bar;
  function hide() { if (bar) bar.classList.add('off'); }
  function show(now) {
    if (!bar) {
      bar = D.createElement('div'); bar.className = now ? 'ckb' : 'ckb off'; bar.setAttribute('role', 'dialog'); bar.setAttribute('aria-label', 'Cookies');
      bar.innerHTML = '<b>' + T.t + '</b><p>' + T.p + '<a href="' + T.href + '">' + T.pl + '</a>.</p>'
        + '<div class="ckc" hidden><label><input type="checkbox" data-c="m"><span><b>' + T.m + '</b>' + T.md + '</span></label><label><input type="checkbox" data-c="k"><span><b>' + T.k + '</b>' + T.kd + '</span></label></div>'
        + '<div class="ckbt"><button type="button" class="pill d" data-a="all">' + T.all + '</button><button type="button" class="pill o" data-a="no">' + T.no + '</button><button type="button" class="pill o" data-a="pick">' + T.pick + '</button></div>';
      D.body.appendChild(bar);
      bar.addEventListener('click', function (e) {
        var b = e.target.closest('button'); if (!b) return;
        var a = b.dataset.a, box = bar.querySelector('.ckc');
        if (a === 'all') save(1, 1);
        else if (a === 'no') save(0, 0);
        else if (a === 'pick') {
          if (box.hidden) { box.hidden = false; box.querySelector('[data-c=m]').checked = !!(c && c.m); box.querySelector('[data-c=k]').checked = !!(c && c.k); b.textContent = T.save; }
          else save(box.querySelector('[data-c=m]').checked, box.querySelector('[data-c=k]').checked);
        }
      });
    }
    if (!now) requestAnimationFrame(function () { bar.classList.remove('off'); });
  }
  apply();
  if (!c) show(true);
  D.addEventListener('click', function (e) { var a = e.target.closest('[data-ck]'); if (a) { e.preventDefault(); show(false); } });

  /* ---------- eventos ---------- */
  function ev(name, p) { try { if (window.gtag && loaded.m) gtag('event', name, p || {}); } catch (e) {} }
  function lead(servico) { ev('generate_lead', { servico: servico }); try { if (window.fbq && loaded.k) fbq('track', 'Lead', { content_name: servico }); } catch (e) {} }
  D.addEventListener('click', function (e) {
    var a = e.target.closest('a'); if (!a) return;
    var h = a.getAttribute('href') || '';
    if (h.indexOf('https://wa.me') === 0) { ev('contact_click', { metodo: 'whatsapp' }); try { loaded.k && fbq('track', 'Contact'); } catch (x) {} }
    else if (h.indexOf('mailto:') === 0) ev('contact_click', { metodo: 'email' });
    else if (h.indexOf('tel:') === 0) ev('contact_click', { metodo: 'telefone' });
    else if (/^\/(en\/)?trabalhos\/./.test(h)) ev('ver_caso', { caso: h.split('/').pop() });
    else if (a.closest('.lang')) ev('mudar_idioma', { para: a.title || a.textContent.trim() });
    else if (/^https?:/.test(h) && a.host !== location.host) ev('link_externo', { url: a.host });
  });
  D.addEventListener('click', function (e) { var b = e.target.closest('[data-open]'); if (b) ev('abrir_formulario', { servico: b.dataset.pre || '' }); });
  var art = D.querySelector('article.prose:not(.legal)');
  if (art && 'IntersectionObserver' in window) {
    var end = D.createElement('i'); art.appendChild(end);
    var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { ev('artigo_lido', { artigo: location.pathname }); io.disconnect(); } });
    io.observe(end);
  }

  /* ---------- envio dos formulários para /api/lead ---------- */
  function post(body) {
    return fetch('/api/lead', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })
      .then(function (r) { return r.ok; }).catch(function () { return false; });
  }
  function erro(el, ok) {
    var p = el.querySelector('.sf-err');
    if (!p) { p = D.createElement('p'); p.className = 'sf-err'; p.setAttribute('role', 'alert'); el.appendChild(p); }
    p.textContent = ok ? '' : T.err; p.hidden = ok;
  }
  window.sfSend = function (f) {
    var txt = function (el) { return el ? el.textContent.trim() : ''; };
    var sv = [].map.call(f.querySelectorAll('.oc.on'), function (o) { return o.dataset.v; }).join(', ');
    var s1 = f.querySelectorAll('.sf-step[data-s="1"] input'), ta = f.querySelector('textarea'), via = txt(f.querySelector('.cc.on'));
    var msg = [ta && ta.value.trim(), via ? (EN ? 'Reply by: ' : 'Resposta por: ') + via : ''].filter(Boolean).join('\n');
    var body = { nome: s1[0].value, empresa: s1[1].value, email: s1[2].value, telefone: s1[3].value, servico: sv.slice(0, 60), mensagem: msg,
      origem: origem(f.closest('#modal, .modal, [role=dialog]') ? 'Pop-up' : 'Formulário'), website: '' };
    return post(body).then(function (ok) {
      erro(f.querySelector('.sf-step[data-s="2"]') || f, ok);
      if (ok) { lead(sv || 'Geral'); f.querySelectorAll('input,textarea').forEach(function (i) { i.value = ''; }); }
      return ok;
    });
  };
  window.sfLp = function (f) {
    var b = f.querySelector('button[type=submit]'), t0 = b.textContent;
    b.disabled = true; b.textContent = EN ? 'Sending…' : 'A enviar…';
    var site = f.querySelector('[name=website]').value.trim();
    post({ nome: f.querySelector('[name=nome]').value, email: f.querySelector('[name=email]').value, servico: EN ? 'Free website review' : 'Análise gratuita ao site',
      mensagem: (EN ? 'Website to review: ' : 'Site a analisar: ') + site, origem: origem('Landing page'), website: '' })
      .then(function (ok) {
        b.disabled = false; b.textContent = t0; erro(f, ok);
        if (ok) { lead(EN ? 'Free website review' : 'Análise gratuita'); setTimeout(function () { location.href = f.dataset.go; }, 300); }
      });
  };
})();
;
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
