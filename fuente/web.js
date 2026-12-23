(function () {
  'use strict';
  var d = document, WA = '34619408877';
  var $ = function (s, c) { return (c || d).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };
  var quieto = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var wa = function (t) { return 'https://wa.me/' + WA + '?text=' + encodeURIComponent(t); };

  /* Cabecera y menú */
  var head = $('.site-header'), burger = $('.burger'), menu = $('.mobile-nav');
  var alBajar = function () { head.classList.toggle('stuck', scrollY > 8); };
  addEventListener('scroll', alBajar, { passive: true }); alBajar();
  if (burger) {
    var abre = function (v) {
      burger.setAttribute('aria-expanded', v); menu.classList.toggle('open', v);
      burger.setAttribute('aria-label', v ? 'Cerrar menú' : 'Abrir menú');
    };
    burger.addEventListener('click', function () { abre(burger.getAttribute('aria-expanded') !== 'true'); });
    $$('a', menu).forEach(function (a) { a.addEventListener('click', function () { abre(false); }); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && menu.classList.contains('open')) { abre(false); burger.focus(); } });
    d.addEventListener('click', function (e) { if (!head.contains(e.target)) abre(false); });
  }

  /* Web de muestra */
  var form = $('#form-prueba');
  if (form) {
    var nom = form.elements.empresa, ciu = form.elements.ciudad, caja = $('.muestra'), timer;
    var sel = function () { return $('[name=oficio]:checked', form); };
    var pinta = function (demo) {
      var n = nom.value.trim() || demo || 'Tu empresa', c = ciu.value.trim() || 'tu ciudad';
      $$('[data-n]').forEach(function (e) { e.textContent = n; });
      $$('[data-h]').forEach(function (e) { e.textContent = sel().dataset.f + ' en ' + c; });
    };
    var obra = function () {
      var o = sel().dataset.s; caja.setAttribute('data-scene', o); if (o === 'noche') o = 'construccion';
      $$('use', caja).forEach(function (u) { u.setAttribute('href', '#sc-' + o); });
      $$('.scene', caja).forEach(function (s) { s.classList.remove('pinta'); void s.offsetWidth; s.classList.add('pinta'); });
    };
    var para = function () { clearInterval(timer); };
    [nom, ciu].forEach(function (i) { i.addEventListener('input', function () { para(); pinta(); if (nom.value.trim()) $('#prueba-e').hidden = true; }); });
    $$('[name=oficio]', form).forEach(function (r) { r.addEventListener('change', function () { pinta(); obra(); }); });
    if (!quieto) {
      var t = 'Tu empresa', k = 0;
      timer = setInterval(function () { k++; if (nom.value) return para(); pinta(t.slice(0, k)); if (k >= t.length) para(); }, 75);
    }
    pinta();
    /* El plano se pinta cuando la muestra entra en pantalla */
    var om = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { obra(); om.disconnect(); } }, { threshold: .35 });
    om.observe(caja);
    $('#rapida').addEventListener('submit', function (e) {
      e.preventDefault();
      var v = $('#r-emp').value.trim();
      if (v) { para(); nom.value = v; nom.dispatchEvent(new Event('change')); pinta(); }
      $('#prueba').scrollIntoView();
      (v ? ciu : nom).focus({ preventScroll: true });
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var n = nom.value.trim(), c = ciu.value.trim();
      if (!n) { nom.focus(); $('#prueba-e').hidden = false; return; }
      $('#prueba-e').hidden = true;
      open(wa('Hola Jacobo, quiero ver la muestra de mi web.\nEmpresa: ' + n + (c ? '\nCiudad: ' + c : '') + '\nOficio: ' + sel().value), '_blank', 'noopener');
    });
    nom.addEventListener('change', function () { var x = $('#f-emp'); if (x && !x.value) x.value = nom.value; });
    ciu.addEventListener('change', function () { var x = $('#f-ciu'); if (x && !x.value) x.value = ciu.value; });
  }

  /* Lo que ve el cliente: avanza solo hasta que alguien toca */
  var ve = $('#ve');
  if (ve) {
    var items = $$('.ve-b', ve), pant = $$('.pant', ve), esc = $('.ve-e', ve), vi = 0, vt, manual = quieto, dentro = false;
    var ver = function (i) {
      vi = i; esc.setAttribute('data-i', i);
      items.forEach(function (b, k) { b.classList.toggle('on', k === i); $('button', b).setAttribute('aria-expanded', String(k === i)); });
      pant.forEach(function (p, k) { p.classList.toggle('on', k === i); });
    };
    var ritmo = function () {
      clearInterval(vt); ve.classList.toggle('auto', dentro && !manual);
      if (dentro && !manual) vt = setInterval(function () { ver((vi + 1) % items.length); }, 5200);
    };
    items.forEach(function (b, i) { $('button', b).addEventListener('click', function () { manual = true; ritmo(); ver(i); }); });
    new IntersectionObserver(function (es) { dentro = es[0].isIntersecting; ritmo(); }, { threshold: .4 }).observe(ve);
  }

  /* Antes y después */
  var cmp = $('.cmp');
  if (cmp) {
    var rg = $('input', cmp), pone = function (v) { cmp.style.setProperty('--x', v + '%'); }, pines = $$('.pin', cmp), txts = $$('.pin-t');
    rg.addEventListener('input', function () { cmp.classList.remove('sola'); pone(rg.value); });
    pines.forEach(function (b, i) { b.addEventListener('click', function () {
      pines.forEach(function (x, k) { x.setAttribute('aria-pressed', String(k === i)); txts[k].classList.toggle('on', k === i); });
      var x = parseFloat(b.style.left); if (+rg.value > x - 6) { cmp.classList.add('sola'); rg.value = Math.max(0, x - 14); pone(rg.value); }
    }); });
    if (!quieto) {
      pone(100);
      var ob = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { ob.disconnect(); cmp.classList.add('sola'); setTimeout(function () { pone(rg.value); }, 350); } }, { threshold: .45 });
      ob.observe(cmp);
    }
  }

  /* Simulador de pedido */
  var pd = $('#pedido');
  if (pd) {
    var ms = $('#ped-m'), rn = $('#ped-n');
    var esc2 = function () {
      rn.style.setProperty('--v', (rn.value - rn.min) / (rn.max - rn.min) * 100 + '%');
      $('#ped-o').textContent = rn.value + (pd.dataset.u.charAt(0) === 'ª' ? '' : ' ') + pd.dataset.u;
      ms.textContent = pd.dataset.m.replace('{0}', $('input[name=q]:checked', pd).value).replace('{n}', rn.value);
    };
    pd.addEventListener('input', esc2); esc2();
    pd.addEventListener('submit', function (e) { e.preventDefault(); });
    $$('input[name=q]', pd).forEach(function (r) { r.addEventListener('change', function () { var c = $('.chat'), f = $('.bu-f'); if (r.dataset.s) { f.dataset.scene = r.dataset.s; $('use', f).setAttribute('href', '#sc-' + r.dataset.s); } c.classList.remove('in-v'); void c.offsetWidth; c.classList.add('in-v'); }); });
  }

  /* Informe */
  var rep = $('#rep');
  if (rep) {
    var num = $('.rep-n b', rep), txt = $('.rep-n span', rep), barras = $$('.rep-c i', rep), mb = $$('.rep-m button', rep), cu;
    var cuenta = function (de, a) {
      cancelAnimationFrame(cu); if (quieto) { num.textContent = a; return; }
      var t0 = performance.now(), paso = function (t) { var k = Math.min(1, (t - t0) / 900); num.textContent = Math.round(de + (a - de) * (1 - Math.pow(1 - k, 4))); if (k < 1) cu = requestAnimationFrame(paso); };
      cu = requestAnimationFrame(paso);
    };
    mb.forEach(function (b) {
      b.addEventListener('click', function () {
        var v = b.dataset.v.split(',').map(Number), m = v[5];
        mb.forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
        barras.forEach(function (x, i) { x.style.setProperty('--v', (v[i] / m).toFixed(2)); });
        txt.textContent = b.dataset.l; cuenta(+num.textContent, m);
      });
    });
    var av = $$('.avisos p', rep), giro = 0, at;
    var rueda = function () { giro++; av.forEach(function (p, i) { p.className = 'a' + ((i + giro) % 3); }); };
    var visto1 = false;
    new IntersectionObserver(function (es) {
      var e = es[0].isIntersecting; clearInterval(at);
      if (e && !visto1) { visto1 = true; rep.classList.add('in-v'); cuenta(0, 23); }
      if (e && !quieto) at = setInterval(rueda, 2800);
    }, { threshold: .35 }).observe(rep);
  }

  /* Temas de preguntas */
  var tp = $('.pq-t');
  if (tp) {
    var tb = $$('button', tp), dt = $$('.pq-l details');
    var tema = function (g, anima) { var n = 0; dt.forEach(function (x) { var s = x.dataset.g === g; x.hidden = !s; x.classList.remove('entra'); if (s && anima) { x.style.setProperty('--i', n++); void x.offsetWidth; x.classList.add('entra'); } }); };
    tp.hidden = false; tema('0');
    tb.forEach(function (b) { b.addEventListener('click', function () { tb.forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); }); tema(b.dataset.g, true); }); });
  }

  /* Entradas */
  var oe = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in-v'); oe.unobserve(e.target); } }); }, { rootMargin: '0px 0px -14% 0px' });
  $$('.ob,.pasos,.chat').forEach(function (e) { oe.observe(e); });

  /* Packs */
  var notas = { unico: '50 % al empezar y 50 % a la entrega. La cuota no tiene permanencia.', cuota: 'Compromiso de 24 meses, con la web y el mantenimiento incluidos.' };
  $$('[data-pago]').forEach(function (b, _, todos) {
    b.addEventListener('click', function () {
      var m = b.getAttribute('data-pago');
      if (b.getAttribute('aria-pressed') === 'true') return;
      todos.forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
      $('#pago-n').textContent = notas[m];
      $$('.precio').forEach(function (p) { p.classList.add('cambia'); });
      setTimeout(function () {
        $$('[data-unico]').forEach(function (e) { e.innerHTML = e.getAttribute('data-' + m); });
        $$('.precio').forEach(function (p) { p.classList.remove('cambia'); });
      }, quieto ? 0 : 150);
    });
  });
  $$('[data-need]').forEach(function (a) { a.addEventListener('click', function () { var s = $('#f-que'); if (s) s.value = a.getAttribute('data-need'); }); });

  /* Opiniones: se editan en /assets/js/opiniones.js */
  var pista = $('#reviews-track'), lista = window.RESENAS || [];
  if (pista && lista.length) {
    var el = function (t, c, x) { var n = d.createElement(t); if (c) n.className = c; if (x) n.textContent = x; return n; };
    lista.concat(lista).forEach(function (r, i) {
      var f = el('figure', 'review'), s = el('div', 'stars', '★★★★★'), q = el('blockquote', '', '“' + r.texto + '”'), c = el('figcaption'), w = el('div'), a;
      s.setAttribute('role', 'img'); s.setAttribute('aria-label', '5 de 5 estrellas');
      if (r.foto) { a = el('img'); a.src = r.foto; a.alt = ''; a.width = a.height = 46; a.loading = 'lazy'; }
      else a = el('span', 'ini', r.nombre.split(' ').map(function (p) { return p[0]; }).slice(0, 2).join(''));
      w.appendChild(el('strong', '', r.nombre)); w.appendChild(el('small', '', r.negocio || 'Cliente de Reseñalo'));
      c.appendChild(a); c.appendChild(w); [s, q, c].forEach(function (n) { f.appendChild(n); });
      if (i >= lista.length) f.setAttribute('aria-hidden', 'true');
      pista.appendChild(f);
    });
    pista.style.setProperty('--dur', lista.length * 6 + 's');
    $('#opiniones').hidden = false;
  }

  /* Contacto */
  var fc = $('#form-contacto');
  if (fc) fc.addEventListener('submit', function (e) {
    e.preventDefault();
    var el = fc.elements, err = $('#form-e'), falta = !el.nombre.value.trim() ? el.nombre : !el.negocio.value.trim() ? el.negocio : !el.privacidad.checked ? el.privacidad : null;
    [el.nombre, el.negocio].forEach(function (i) { i.removeAttribute('aria-invalid'); });
    if (falta) {
      err.textContent = falta === el.privacidad ? 'Marca la casilla de privacidad para poder enviarlo.' : falta === el.nombre ? 'Escribe tu nombre.' : 'Escribe el nombre de tu empresa.';
      err.hidden = false; if (falta !== el.privacidad) falta.setAttribute('aria-invalid', 'true'); falta.focus(); return;
    }
    err.hidden = true;
    var m = 'Hola Jacobo, soy ' + el.nombre.value.trim() + '.\nEmpresa: ' + el.negocio.value.trim() + (el.ciudad.value.trim() ? '\nCiudad: ' + el.ciudad.value.trim() : '') + '\nMe interesa: ' + el.necesidad.value + (el.mensaje.value.trim() ? '\n' + el.mensaje.value.trim() : '');
    open(wa(m), '_blank', 'noopener');
  });

  /* El botón flotante se aparta en portada y contacto */
  var fl = $('.wa-float');
  if (fl) {
    var visto = {}, of = new IntersectionObserver(function (es) {
      es.forEach(function (e) { visto[e.target.id] = e.isIntersecting; });
      fl.classList.toggle('fuera', !!(visto.inicio || visto.contacto));
    });
    $$('#inicio,#contacto').forEach(function (s) { of.observe(s); });
  }
  var y = $('#year'); if (y) y.textContent = new Date().getFullYear();
})();
