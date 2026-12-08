/* Utilidades compartidas de las explicaciones interactivas · SW2 Sistema de Ventas
 * Sin dependencias. Funciona abriendo el HTML con doble clic (file://).
 * Requiere que antes se cargue assets/calendario.js (window.CURSO). */
(function () {
  'use strict';

  var PREFIJO = 'sw2-sales:';

  // ---------- Almacenamiento seguro (localStorage puede estar bloqueado) ----------
  var almacen = {
    leer: function (clave, porDefecto) {
      try {
        var v = window.localStorage.getItem(PREFIJO + clave);
        return v === null ? porDefecto : JSON.parse(v);
      } catch (e) { return porDefecto; }
    },
    guardar: function (clave, valor) {
      try { window.localStorage.setItem(PREFIJO + clave, JSON.stringify(valor)); } catch (e) { /* sin persistencia */ }
    },
    borrar: function (clave) {
      try { window.localStorage.removeItem(PREFIJO + clave); } catch (e) { /* nada */ }
    }
  };

  // ---------- Progreso por semana ----------
  // { pasosVistos: [0,1,...], totalPasos: n, quiz: { correctas, total } }
  function claveSemana(n) { return 'semana-' + String(n).padStart(2, '0'); }
  var progreso = {
    de: function (n) {
      return almacen.leer(claveSemana(n), { pasosVistos: [], totalPasos: 0, quiz: null });
    },
    actualizar: function (n, cambio) {
      var p = progreso.de(n);
      cambio(p);
      almacen.guardar(claveSemana(n), p);
      return p;
    },
    // Porcentaje 0..100: 70 % recorrido + 30 % quiz.
    porcentaje: function (n) {
      var p = progreso.de(n);
      var rec = p.totalPasos ? p.pasosVistos.length / p.totalPasos : 0;
      var qz = p.quiz && p.quiz.total ? p.quiz.correctas / p.quiz.total : 0;
      return Math.round((rec * 0.7 + qz * 0.3) * 100);
    }
  };

  // ---------- Tema claro / oscuro ----------
  function aplicarTema(tema) {
    document.documentElement.setAttribute('data-tema', tema);
    var b = document.querySelector('[data-accion="tema"]');
    if (b) {
      b.setAttribute('aria-pressed', tema === 'oscuro' ? 'true' : 'false');
      b.textContent = tema === 'oscuro' ? '☀️ Claro' : '🌙 Oscuro';
    }
  }
  function iniciarTema() {
    var guardado = almacen.leer('tema', null);
    var sistema = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'oscuro' : 'claro';
    aplicarTema(guardado || sistema);
    var b = document.querySelector('[data-accion="tema"]');
    if (b) b.addEventListener('click', function () {
      var nuevo = document.documentElement.getAttribute('data-tema') === 'oscuro' ? 'claro' : 'oscuro';
      almacen.guardar('tema', nuevo);
      aplicarTema(nuevo);
    });
  }

  // ---------- Utilidades DOM ----------
  function el(etiqueta, atributos, hijos) {
    var n = document.createElement(etiqueta);
    Object.keys(atributos || {}).forEach(function (k) {
      if (k === 'texto') n.textContent = atributos[k];
      else if (k === 'html') n.innerHTML = atributos[k];
      else n.setAttribute(k, atributos[k]);
    });
    (hijos || []).forEach(function (h) { if (h) n.appendChild(h); });
    return n;
  }
  function escapar(s) {
    return String(s).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }

  // ---------- Recorrido paso a paso ----------
  // opciones: { semana, pasos: [{titulo, html, ...}], panel, alMostrar(i, paso) }
  function recorrido(raiz, opciones) {
    var pasos = opciones.pasos;
    var titulo = raiz.querySelector('[data-paso-titulo]');
    var cuerpo = raiz.querySelector('[data-paso-cuerpo]');
    var numero = raiz.querySelector('[data-paso-numero]');
    var ant = raiz.querySelector('[data-paso="anterior"]');
    var sig = raiz.querySelector('[data-paso="siguiente"]');
    var puntos = raiz.querySelector('[data-paso-puntos]');
    var actual = 0;

    progreso.actualizar(opciones.semana, function (p) { p.totalPasos = pasos.length; });

    var botones = pasos.map(function (paso, i) {
      var b = el('button', { type: 'button', 'aria-label': 'Paso ' + (i + 1) + ': ' + paso.titulo, texto: String(i + 1) });
      b.addEventListener('click', function () { ir(i); });
      puntos.appendChild(b);
      return b;
    });

    function marcarVistos() {
      var vistos = progreso.de(opciones.semana).pasosVistos;
      botones.forEach(function (b, i) { b.classList.toggle('visto', vistos.indexOf(i) >= 0); });
    }

    function ir(i) {
      actual = Math.max(0, Math.min(pasos.length - 1, i));
      var paso = pasos[actual];
      numero.textContent = (actual + 1) + '/' + pasos.length;
      titulo.textContent = paso.titulo;
      cuerpo.innerHTML = paso.html;
      ant.disabled = actual === 0;
      sig.disabled = actual === pasos.length - 1;
      botones.forEach(function (b, j) {
        if (j === actual) b.setAttribute('aria-current', 'step'); else b.removeAttribute('aria-current');
      });
      progreso.actualizar(opciones.semana, function (p) {
        if (p.pasosVistos.indexOf(actual) < 0) p.pasosVistos.push(actual);
      });
      marcarVistos();
      if (opciones.alMostrar) opciones.alMostrar(actual, paso);
    }

    ant.addEventListener('click', function () { ir(actual - 1); });
    sig.addEventListener('click', function () { ir(actual + 1); });
    raiz.addEventListener('keydown', function (e) {
      if (e.target.closest('select, input, textarea')) return;
      if (e.key === 'ArrowRight') { ir(actual + 1); e.preventDefault(); }
      if (e.key === 'ArrowLeft') { ir(actual - 1); e.preventDefault(); }
    });
    ir(0);
    return { ir: ir };
  }

  // ---------- Mini-quiz con retroalimentación inmediata ----------
  // preguntas: [{ texto, opciones: [..], correcta: idx, explicacion }]
  function quiz(raiz, opciones) {
    var preguntas = opciones.preguntas;
    var marcador = raiz.querySelector('[data-quiz-puntaje]');
    var lista = raiz.querySelector('[data-quiz-preguntas]');
    var reiniciar = raiz.querySelector('[data-quiz-reiniciar]');
    var respuestas = {};

    function puntaje() {
      var c = 0, r = 0;
      Object.keys(respuestas).forEach(function (k) { r++; if (respuestas[k]) c++; });
      marcador.textContent = 'Respondiste ' + r + ' de ' + preguntas.length + ' · Correctas: ' + c;
      if (r === preguntas.length) {
        progreso.actualizar(opciones.semana, function (p) {
          if (!p.quiz || c >= p.quiz.correctas) p.quiz = { correctas: c, total: preguntas.length };
        });
        marcador.textContent += c === preguntas.length ? ' · ¡Excelente! 🎉' : ' · Revisa las explicaciones y vuelve a intentarlo.';
      }
    }

    function dibujar() {
      lista.innerHTML = '';
      respuestas = {};
      preguntas.forEach(function (q, i) {
        var retro = el('div', { class: 'retro', 'aria-live': 'polite' });
        var alternativas = el('div', { class: 'alternativas', role: 'group', 'aria-labelledby': 'q' + i });
        q.opciones.forEach(function (texto, j) {
          var b = el('button', { type: 'button', html: texto });
          b.addEventListener('click', function () {
            var ok = j === q.correcta;
            respuestas[i] = ok;
            Array.prototype.forEach.call(alternativas.children, function (x, k) {
              x.disabled = true;
              if (k === q.correcta) x.classList.add('correcta');
            });
            if (!ok) b.classList.add('incorrecta');
            retro.innerHTML = (ok ? '✅ <strong>Correcto.</strong> ' : '❌ <strong>No exactamente.</strong> ') + q.explicacion;
            puntaje();
          });
          alternativas.appendChild(b);
        });
        lista.appendChild(el('div', { class: 'pregunta' }, [
          el('p', { id: 'q' + i, html: (i + 1) + '. ' + q.texto }), alternativas, retro
        ]));
      });
      puntaje();
    }

    if (reiniciar) reiniciar.addEventListener('click', dibujar);
    dibujar();
  }

  // ---------- Navegación entre semanas ----------
  function navegacion(numero) {
    var C = window.CURSO;
    if (!C) return;
    var s = C.semanas.filter(function (x) { return x.numero === numero; })[0];
    document.querySelectorAll('[data-enlace="guia"]').forEach(function (a) { a.href = s.guia; });
    document.querySelectorAll('[data-enlace="rama"]').forEach(function (a) { a.href = C.urlRepo + '/tree/' + s.rama; });
    document.querySelectorAll('[data-enlace="meditacion"]').forEach(function (a) { a.href = s.meditacion; });
    document.querySelectorAll('[data-dato="fecha"]').forEach(function (x) { x.textContent = s.fechas; });
    var nav = document.querySelector('[data-nav-semanas]');
    if (!nav) return;
    function enlace(otra, clase, flecha) {
      if (!otra) return el('span');
      var texto = flecha === '←' ? '← Semana ' + otra.numero + ': ' + otra.tema : 'Semana ' + otra.numero + ': ' + otra.tema + ' →';
      if (!otra.publicada) return el('span', { class: 'boton ' + clase, 'aria-disabled': 'true', texto: texto + ' (próximamente)' });
      return el('a', { class: 'boton ' + clase, href: '../semana-' + String(otra.numero).padStart(2, '0') + '/index.html', texto: texto });
    }
    var prev = C.semanas.filter(function (x) { return x.numero === numero - 1; })[0];
    var next = C.semanas.filter(function (x) { return x.numero === numero + 1; })[0];
    nav.appendChild(enlace(prev, 'anterior', '←'));
    nav.appendChild(enlace(next, 'siguiente', '→'));
  }


  // ---------- Lista ordenable: arrastrar con mouse/táctil o mover con teclado ----------
  // Espacio/Enter agarra o suelta el elemento; ↑ ↓ lo mueven. alCambiar(ordenDeIds) se llama tras cada cambio.
  function ordenable(lista, alCambiar) {
    var arrastrado = null;
    function avisar() {
      Array.prototype.forEach.call(lista.children, function (li, i) {
        var pos = li.querySelector('.pos'); if (pos) pos.textContent = (i + 1) + '.';
      });
      if (alCambiar) alCambiar(Array.prototype.map.call(lista.children, function (li) { return li.getAttribute('data-id'); }));
    }
    function preparar(li) {
      li.setAttribute('draggable', 'true');
      li.setAttribute('tabindex', '0');
      li.setAttribute('aria-roledescription', 'elemento ordenable');
      li.addEventListener('dragstart', function (e) {
        arrastrado = li; li.classList.add('arrastrando');
        try { e.dataTransfer.setData('text/plain', li.getAttribute('data-id')); e.dataTransfer.effectAllowed = 'move'; } catch (x) { /* nada */ }
      });
      li.addEventListener('dragend', function () { li.classList.remove('arrastrando'); arrastrado = null; avisar(); });
      li.addEventListener('dragover', function (e) {
        e.preventDefault();
        if (!arrastrado || arrastrado === li) return;
        var r = li.getBoundingClientRect();
        lista.insertBefore(arrastrado, (e.clientY - r.top) > r.height / 2 ? li.nextSibling : li);
      });
      li.addEventListener('keydown', function (e) {
        var agarrado = li.classList.contains('agarrado');
        if (e.key === ' ' || e.key === 'Enter') {
          e.preventDefault(); li.classList.toggle('agarrado');
          li.setAttribute('aria-pressed', li.classList.contains('agarrado') ? 'true' : 'false');
          return;
        }
        if (!agarrado) return;
        if (e.key === 'ArrowUp' && li.previousElementSibling) { lista.insertBefore(li, li.previousElementSibling); e.preventDefault(); li.focus(); avisar(); }
        if (e.key === 'ArrowDown' && li.nextElementSibling) { lista.insertBefore(li.nextElementSibling, li); e.preventDefault(); li.focus(); avisar(); }
        if (e.key === 'Escape') { li.classList.remove('agarrado'); }
      });
    }
    Array.prototype.forEach.call(lista.children, preparar);
    avisar();
    return { refrescar: function () { Array.prototype.forEach.call(lista.children, function (li) { if (!li.hasAttribute('draggable')) preparar(li); }); avisar(); } };
  }

  // ---------- Pestañas accesibles ----------
  // <div class="pestanas" role="tablist"><button role="tab" aria-controls="panel-x">...</button></div>
  function pestanas(contenedor, alCambiar) {
    var tabs = Array.prototype.slice.call(contenedor.querySelectorAll('[role="tab"]'));
    function activar(t) {
      tabs.forEach(function (x) {
        var sel = x === t;
        x.setAttribute('aria-selected', sel ? 'true' : 'false');
        x.setAttribute('tabindex', sel ? '0' : '-1');
        var p = document.getElementById(x.getAttribute('aria-controls'));
        if (p) p.classList.toggle('oculto', !sel);
      });
      if (alCambiar) alCambiar(t);
    }
    tabs.forEach(function (t, i) {
      t.classList.add('boton', 'chico');
      t.addEventListener('click', function () { activar(t); });
      t.addEventListener('keydown', function (e) {
        var j = null;
        if (e.key === 'ArrowRight') j = (i + 1) % tabs.length;
        if (e.key === 'ArrowLeft') j = (i - 1 + tabs.length) % tabs.length;
        if (j !== null) { tabs[j].focus(); activar(tabs[j]); e.preventDefault(); }
      });
    });
    activar(tabs.filter(function (t) { return t.getAttribute('aria-selected') === 'true'; })[0] || tabs[0]);
  }

  window.Curso = {
    almacen: almacen, progreso: progreso, recorrido: recorrido, quiz: quiz,
    navegacion: navegacion, el: el, escapar: escapar, iniciarTema: iniciarTema,
    ordenable: ordenable, pestanas: pestanas
  };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciarTema);
  else iniciarTema();
})();
