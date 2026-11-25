"""HTML shells for the static site.

Identifiers/comments: English. User-facing UI copy: es-EC (the course language).
All URLs emitted here are RELATIVE so the site works from any base path
(local file tree or GitHub Pages project subpath).
"""

import json
from html import escape

SITE_NAME = "Academia de Arquitectura de Software e IA"
SITE_TAG = "es-EC"

HEAD = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="generator" content="sitio/estatico">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="{otype}">
<link rel="stylesheet" href="{p}assets/estilo.css">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>&#127959;</text></svg>">
{extra}
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<header class="barra">
  <div class="barra-in">
    <a class="marca" href="{p}index.html">
      <span class="marca-ico" aria-hidden="true">&#127959;</span>
      <span class="marca-txt">{site}<small>{tag}</small></span>
    </a>
    <nav class="barra-nav" aria-label="Principal">
      <a href="{p}index.html#temario">Temario</a>
      <a href="{p}index.html#como">Cómo funciona</a>
      <a href="{p}index.html#repositorio">Repositorio</a>
    </nav>
    <button class="buscador-btn" id="btn-buscar" type="button" aria-label="Buscar">
      <span>Buscar lecciones&hellip;</span><kbd>&#8984;K</kbd>
    </button>
  </div>
</header>
<main id="contenido">
"""

FOOT = """</main>
<footer class="pie">
  <div class="pie-in">
    <div class="pie-col">
      <strong>{site}</strong>
      <p>Material derivado de <a href="https://github.com/Alexey-Popov/awesome-ai-architect">Alexey-Popov/awesome-ai-architect</a>, bajo licencia MIT. Traducciones parciales y material pedagógico propio en español (es-EC).</p>
    </div>
    <div class="pie-col">
      <strong>Licencia</strong>
      <p><a href="{p}LICENSE">MIT — aviso de copyright original</a> · <a href="{p}NOAI-ADDENDUM.md">NOAI Addendum</a></p>
    </div>
    <div class="pie-col">
      <strong>Tu progreso</strong>
      <p><span id="pie-progreso">0</span> de <span id="pie-total">0</span> lecciones marcadas como leídas. Se guarda solo en tu navegador.</p>
      <button class="enlace-btn" id="btn-reset" type="button">Reiniciar progreso</button>
    </div>
  </div>
</footer>
<div class="modal" id="modal-buscar" hidden>
  <div class="modal-fondo" data-cierra></div>
  <div class="modal-caja" role="dialog" aria-modal="true" aria-label="Buscar">
    <div class="modal-campo">
      <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M11 19a8 8 0 1 0 0-16 8 8 0 0 0 0 16Zm10 2-4.35-4.35"/></svg>
      <input type="search" id="input-buscar" placeholder="Buscar en {site}..." autocomplete="off" spellcheck="false">
      <kbd>ESC</kbd>
    </div>
    <ul class="modal-res" id="resultados" role="listbox"></ul>
    <div class="modal-pie">↑↓ navegar · ⏎ abrir · esc cerrar</div>
  </div>
</div>
<script>window.__BASE__={base_js}; window.__TOTAL__={total_js}; window.__LECCIONES__={lesson_keys};</script>
<script src="{p}assets/app.js"></script>
</body>
</html>
"""

JSONLD_COURSE = """<script type="application/ld+json">{json}</script>"""


def _e(v):
    return escape(str(v or ""), quote=True)


def head(title, desc, prefix, otype="website", extra="", base_js=""):
    return HEAD.format(
        title=_e(title), desc=_e(desc), p=prefix, otype=otype,
        extra=extra, site=SITE_NAME, tag=SITE_TAG, base_js=base_js,
    )


def foot(prefix, base_js="", total=0, claves_leccion=()):
    return FOOT.format(p=prefix, site=SITE_NAME, base_js=base_js, total_js=int(total),
                       lesson_keys=json.dumps(list(claves_leccion), ensure_ascii=False))


def home(contenido, prefix, extra="", base_js="", total=0, claves_leccion=()):
    return head(f"{SITE_NAME} — Ruta introductoria en español",
                "Academia personalizada de arquitectura de software e IA en español (es-EC): 12 módulos, laboratorios y evaluaciones.",
                prefix, extra=extra, base_js=base_js) + contenido + foot(prefix, base_js, total, claves_leccion)


def pagina(title, desc, contenido, prefix, otype="article", extra="", base_js="", total=0, claves_leccion=()):
    return head(title, desc, prefix, otype=otype, extra=extra, base_js=base_js) + contenido + foot(prefix, base_js, total, claves_leccion)
