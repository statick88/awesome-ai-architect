/* Client-side behaviour: search (⌘K), read-progress (localStorage),
   TOC scroll-spy, copy buttons, Mermaid rendering.
   No external dependencies; Mermaid is bundled locally.
   UI strings: es-EC. */
(function () {
  'use strict';

  var BASE = window.__BASE__ || '';
  var KEY = 'aaai:leidos';
  var TOTAL_KEY = 'aaai:total';
  var LECCIONES = Array.isArray(window.__LECCIONES__) ? window.__LECCIONES__ : [];
  var LECCIONES_VALIDAS = LECCIONES.reduce(function (out, id) { out[id] = true; return out; }, {});

  function leer() {
    try { return JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) { return {}; }
  }
  function guardar(o) {
    try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) { /* private mode */ }
  }
  function soloLeccionesActuales(leidos) {
    var limpios = {};
    Object.keys(leidos).forEach(function (id) {
      if (LECCIONES_VALIDAS[id] && leidos[id]) limpios[id] = true;
    });
    return limpios;
  }
  function totalVisible() {
    return parseInt(window.__TOTAL__ || '0', 10) || 0;
  }
  function etiquetaTotal() {
    var total = totalVisible();
    return total ? String(total) + ' rutas de estudio' : 'las rutas de estudio';
  }

  /* ---------- read progress ---------- */
  var pagina = document.body.getAttribute('data-pagina');

  function pintarProgreso() {
    var almacenados = leer();
    var leidos = soloLeccionesActuales(almacenados);
    if (Object.keys(leidos).length !== Object.keys(almacenados).length) guardar(leidos);
    var n = Object.keys(leidos).length;
    var total = 0;
    try { total = parseInt(localStorage.getItem(TOTAL_KEY) || '0', 10) || 0; } catch (e) {}
    var generado = parseInt(window.__TOTAL__ || '0', 10) || 0;
    if (generado && total !== generado) {
      total = generado;
      try { localStorage.setItem(TOTAL_KEY, String(total)); } catch (e) { /* private mode */ }
    }
    var fPie = document.getElementById('pie-progreso');
    var tPie = document.getElementById('pie-total');
    if (fPie) fPie.textContent = String(n);
    if (tPie) tPie.textContent = String(total);
    var relleno = document.querySelector('.progreso-relleno');
    var num = document.querySelector('.progreso-num');
    if (relleno && total) relleno.style.width = Math.round((n / total) * 100) + '%';
    if (num) num.textContent = total ? n + ' / ' + total : '—';
    document.querySelectorAll('[data-leido-id]').forEach(function (el) {
      var id = el.getAttribute('data-leido-id');
      var ok = !!leidos[id];
      el.classList.toggle('marcado', ok);
      el.textContent = ok ? '✓ Leída' : 'Marcar como leída';
    });
    document.querySelectorAll('[data-lesson]').forEach(function (el) {
      var ok = !!leidos[el.getAttribute('data-lesson')];
      var badge = el.querySelector('.ok');
      if (badge) badge.textContent = ok ? '✓' : '';
    });
  }

  if (pagina) {
    var btn = document.querySelector('.leido-btn');
    if (btn) {
      btn.setAttribute('data-leido-id', pagina);
      btn.addEventListener('click', function () {
        var leidos = leer();
        leidos[pagina] = !leidos[pagina];
        guardar(leidos);
        pintarProgreso();
      });
    }
  }

  var reset = document.getElementById('btn-reset');
  if (reset) {
    reset.addEventListener('click', function () {
      if (confirm('¿Reiniciar todo tu progreso de lectura?')) {
        guardar({});
        pintarProgreso();
      }
    });
  }

  /* ---------- search ---------- */
  var indice = null;
  var cargando = null;
  var modal = document.getElementById('modal-buscar');
  var input = document.getElementById('input-buscar');
  var lista = document.getElementById('resultados');
  var sel = -1;

  function cargarIndice() {
    if (indice) return Promise.resolve(indice);
    if (!cargando) {
      cargando = fetch(BASE + 'assets/buscar-index.json')
        .then(function (r) { return r.json(); })
        .then(function (d) { indice = d; return indice; })
        .catch(function () { indice = []; return indice; });
    }
    return cargando;
  }

  var RE_DIAC = new RegExp('[\\u0300-\\u036f]', 'g');
  function normalizar(s) {
    return s.toLowerCase().normalize('NFD').replace(RE_DIAC, '');
  }

  function buscar(q) {
    if (!indice) return [];
    var terms = normalizar(q).split(/\s+/).filter(Boolean);
    if (!terms.length) return [];
    return indice.map(function (it) {
      var tit = normalizar(it.t);
      var sn = normalizar(it.s || '');
      var mod = normalizar(it.m || '');
      var score = 0;
      for (var i = 0; i < terms.length; i++) {
        var t = terms[i];
        if (tit.indexOf(t) === 0) score += 6;
        else if (tit.indexOf(t) > -1) score += 4;
        else if (mod.indexOf(t) > -1) score += 2;
        else if (sn.indexOf(t) > -1) score += 1;
        else return 0;
      }
      return { it: it, score: score };
    }).filter(function (r) { return r.score > 0; })
      .sort(function (a, b) { return b.score - a.score; })
      .slice(0, 20);
  }

  function pintarResultados(res) {
    sel = -1;
    if (!res.length) {
      lista.innerHTML = '<li class="modal-vacio">Sin resultados. Prueba con otras palabras.</li>';
      return;
    }
    lista.innerHTML = res.map(function (r) {
      var it = r.it;
      return '<li><a href="' + BASE + it.u + '">' +
        '<span class="r-mod">' + it.m + '</span>' +
        '<span class="r-tit">' + it.t + '</span>' +
        (it.s ? '<span class="r-sn">' + it.s + '</span>' : '') +
        '</a></li>';
    }).join('');
  }

  function abrirModal() {
    if (!modal) return;
    modal.hidden = false;
    input.value = '';
    lista.innerHTML = '<li class="modal-vacio">Escribe para buscar en ' + etiquetaTotal() + '…</li>';
    input.focus();
    cargarIndice();
  }
  function cerrarModal() {
    if (modal) modal.hidden = true;
  }

  var btnBuscar = document.getElementById('btn-buscar');
  if (btnBuscar) btnBuscar.addEventListener('click', abrirModal);
  if (modal) {
    modal.querySelector('[data-cierra]').addEventListener('click', cerrarModal);
  }
  if (input) {
    input.addEventListener('input', function () {
      var q = input.value.trim();
      if (!q) {
        lista.innerHTML = '<li class="modal-vacio">Escribe para buscar en ' + etiquetaTotal() + '…</li>';
        return;
      }
      cargarIndice().then(function () { pintarResultados(buscar(q)); });
    });
    input.addEventListener('keydown', function (e) {
      var items = lista.querySelectorAll('li');
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        e.preventDefault();
        if (!items.length) return;
        sel += (e.key === 'ArrowDown' ? 1 : -1);
        if (sel < 0) sel = items.length - 1;
        if (sel >= items.length) sel = 0;
        items.forEach(function (li, i) { li.classList.toggle('sel', i === sel); });
        items[sel].scrollIntoView({ block: 'nearest' });
      } else if (e.key === 'Enter') {
        var target = items[sel >= 0 ? sel : 0];
        if (target && target.querySelector('a')) {
          e.preventDefault();
          target.querySelector('a').click();
        }
      } else if (e.key === 'Escape') {
        cerrarModal();
      }
    });
  }

  document.addEventListener('keydown', function (e) {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      if (modal && !modal.hidden) cerrarModal(); else abrirModal();
    } else if (e.key === 'Escape') {
      cerrarModal();
    }
  });

  /* ---------- copy buttons ---------- */
  document.querySelectorAll('.cuerpo pre:not(.mermaid)').forEach(function (pre) {
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'copia-btn';
    b.textContent = 'Copiar';
    b.addEventListener('click', function () {
      var code = pre.querySelector('code');
      var txt = (code || pre).innerText;
      if (navigator.clipboard) {
        navigator.clipboard.writeText(txt).then(function () {
          b.textContent = '✓ Copiado';
          setTimeout(function () { b.textContent = 'Copiar'; }, 1600);
        });
      }
    });
    pre.appendChild(b);
  });

  /* ---------- TOC scroll-spy ---------- */
  var tocLinks = document.querySelectorAll('.indice a');
  if (tocLinks.length && 'IntersectionObserver' in window) {
    var map = {};
    var heads = [];
    tocLinks.forEach(function (a) {
      var id = decodeURIComponent(a.getAttribute('href').slice(1));
      var el = document.getElementById(id);
      if (el) { map[id] = a; heads.push(el); }
    });
    var actual = null;
    var obs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          actual = en.target.id;
          tocLinks.forEach(function (a) { a.classList.remove('activo'); });
          if (map[actual]) map[actual].classList.add('activo');
        }
      });
    }, { rootMargin: '-70px 0px -70% 0px' });
    heads.forEach(function (h) { obs.observe(h); });
  }

  /* ---------- mermaid ---------- */
  async function renderMermaid() {
    if (typeof mermaid === 'undefined') return;
    mermaid.initialize({
      startOnLoad: false,
      theme: 'neutral',
      securityLevel: 'strict',
      fontFamily: "'Plus Jakarta Sans', system-ui, sans-serif",
      flowchart: { useMaxWidth: true, htmlLabels: true },
      themeVariables: { background: '#ffffff' }
    });
    var diagrams = document.querySelectorAll('pre.mermaid');
    for (var i = 0; i < diagrams.length; i++) {
      var el = diagrams[i];
      el.id = 'mmd-' + i;
      try {
        var result = await mermaid.render('mmdg-' + i, el.textContent);
        var svg = typeof result === 'string' ? result : result && result.svg;
        if (typeof svg !== 'string') continue;
        el.innerHTML = svg;
        if (typeof result.bindFunctions === 'function') result.bindFunctions(el);
      } catch (e) { /* keep raw text visible and continue rendering */ }
    }
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', renderMermaid);
  } else {
    renderMermaid();
  }

  pintarProgreso();
})();
