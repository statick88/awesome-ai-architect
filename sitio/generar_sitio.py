#!/usr/bin/env python3
"""Generate the static course site from the 86 Markdown documents.

Source of truth for the syllabus: sitio/fuentes.json (module names are
verbatim from curriculo/diseno-curricular.md). Output: <repo>/docs,
ready for GitHub Pages "Deploy from a branch -> /docs".

Language rule (S15): a lesson uses es-EC/<logical path> when that
translated file exists, otherwise the original at <logical path>.

Identifiers/comments: English. Generated UI copy: es-EC.
"""

import argparse
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(AQUI)                       # fork root
ES_EC = os.path.join(REPO, "es-EC")
DOCS = None
IMG_ORIG = os.path.join(REPO, "img")

sys.path.insert(0, AQUI)
import plantillas  # noqa: E402

EXT_IMG = (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".avif")

avisos = []
entradas_requeridas_faltantes = []
AUDIO_POR_LECCION = {}
AUDIO_DISPONIBLE = set()


def aviso(msg):
    avisos.append(msg)


def entrada_requerida_faltante(msg):
    entradas_requeridas_faltantes.append(msg)


# --------------------------------------------------------------------------
# Source documents
# --------------------------------------------------------------------------

def frontmatter(texto):
    """Return (meta dict, body). Minimal YAML: scalar `key: value` pairs."""
    if not texto.startswith("---"):
        return {}, texto
    fin = texto.find("\n---", 3)
    if fin < 0:
        return {}, texto
    bloque = texto[3:fin]
    cuerpo = texto[fin + 4:].lstrip("\n")
    meta = {}
    for linea in bloque.splitlines():
        if ":" in linea and not linea.startswith((" ", "\t")):
            k, v = linea.split(":", 1)
            meta[k.strip()] = v.strip().strip("\"'")
    return meta, cuerpo


def primera_leyenda(texto):
    m = re.search(r"^#\s+(.+)$", texto, re.M)
    return m.group(1).strip() if m else None


def titulo_legible(stem):
    return re.sub(r"[-_]+", " ", stem).strip().capitalize()


def cargar_fuente(logical):
    """Prefer the es-EC translation, fall back to the original."""
    trad = os.path.join(ES_EC, logical)
    if os.path.isfile(trad):
        return trad, True
    orig = os.path.join(REPO, logical)
    if os.path.isfile(orig):
        return orig, False
    return None, False


# --------------------------------------------------------------------------
# Pandoc
# --------------------------------------------------------------------------

def pandoc_a_html(md_text):
    r = subprocess.run(
        ["pandoc", "-f", "markdown", "-t", "html5", "--wrap=none", "--no-highlight"],
        input=md_text.encode("utf-8"), capture_output=True,
    )
    if r.returncode != 0:
        raise RuntimeError("pandoc failed: " + r.stderr.decode("utf-8", "replace"))
    return r.stdout.decode("utf-8")


def post_proceso(html):
    """Mermaid fences -> <pre class="mermaid">, language tags -> data-lang."""
    def mermaid(m):
        inner = m.group(1)
        return '<pre class="mermaid">%s</pre>' % inner

    html = re.sub(
        r'<pre[^>]*>\s*<code[^>]*\blanguage-mermaid\b[^>]*>(.*?)</code>\s*</pre>',
        mermaid, html, flags=re.S)

    def datalang(m):
        lang = m.group(1)
        return '<pre data-lang="%s"><code class="language-%s">' % (lang, lang)

    html = re.sub(r'<pre><code class="language-([^"]+)">', datalang, html)
    html = html.replace("<pre><code>", '<pre><code>')
    return html


# --------------------------------------------------------------------------
# Link rewriting
# --------------------------------------------------------------------------

def rel_ruta(destino_logico, pagina_salida):
    """Relative href from an output page to a site-root-relative path."""
    page_dir = posixpath.dirname(pagina_salida)
    return posixpath.relpath(destino_logico, page_dir or ".")


def resolver_href(href, logical, mapa_paginas):
    """Return (new_href, ok). Keeps external/fragment links untouched."""
    if href.startswith(("http://", "https://", "mailto:", "#", "data:")):
        return href, True
    partes = href.split("#", 1)
    ruta, frag = partes[0], (partes[1] if len(partes) > 1 else "")
    if not ruta:
        return href, True
    base = posixpath.dirname(logical)
    abs_ruta = posixpath.normpath(posixpath.join(base, ruta))
    abs_ruta = abs_ruta.lstrip("./")
    if abs_ruta in mapa_paginas:
        nueva = mapa_paginas[abs_ruta]
        return rel_ruta(nueva, MAPA_PAGINA_ACTUAL) + ("#" + frag if frag else ""), True
    # static files copied verbatim to the site root
    if abs_ruta in ("LICENSE", "NOAI-ADDENDUM.md", "CONTRIBUTING.md", "SECURITY.md"):
        return rel_ruta(abs_ruta, MAPA_PAGINA_ACTUAL) + ("#" + frag if frag else ""), True
    # images and static files living under the site root (img/...)
    if abs_ruta.startswith("img/") or abs_ruta.lower().endswith(EXT_IMG):
        return rel_ruta(abs_ruta, MAPA_PAGINA_ACTUAL) + ("#" + frag if frag else ""), True
    # directory link -> module index
    if abs_ruta.rstrip("/") in DIRECTORIOS:
        return rel_ruta(DIRECTORIOS[abs_ruta.rstrip("/")], MAPA_PAGINA_ACTUAL) + ("/" + frag if frag else ""), True
    return href, False


MAPA_PAGINA_ACTUAL = ""
DIRECTORIOS = {}


def reescribir(html, logical, pagina_salida, mapa_paginas, rotos):
    global MAPA_PAGINA_ACTUAL
    MAPA_PAGINA_ACTUAL = pagina_salida
    # Tutor guides are intentionally excluded from the student-facing build.
    html = re.sub(r'<a href="[^"]*guia-docente\.md">.*?</a>',
                  'material docente no publicado en el sitio estudiantil', html, flags=re.S)

    def en_href(m):
        nuevo, ok = resolver_href(m.group(1), logical, mapa_paginas)
        if not ok:
            rotos.append((logical, m.group(1)))
        return 'href="%s"' % nuevo

    def en_src(m):
        nuevo, ok = resolver_href(m.group(1), logical, mapa_paginas)
        if not ok:
            rotos.append((logical, m.group(1)))
        return 'src="%s"' % nuevo

    html = re.sub(r'href="([^"]+)"', en_href, html)
    html = re.sub(r'src="([^"]+)"', en_src, html)
    return html


# --------------------------------------------------------------------------
# TOC extraction
# --------------------------------------------------------------------------

def extraer_indice(html):
    out = []
    for m in re.finditer(r'<h([23])[^>]*\bid="([^"]+)"[^>]*>(.*?)</h\1>', html, re.S):
        nivel, ident, txt = m.group(1), m.group(2), m.group(3)
        limpio = re.sub(r"<[^>]+>", "", txt).strip()
        out.append({"n": nivel, "id": ident, "t": limpio})
    return out


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------

def argumentos(argv=None):
    parser = argparse.ArgumentParser(description="Genera el sitio estático de la academia.")
    parser.add_argument(
        "--output", default=os.path.join(REPO, "docs"),
        help="Directorio nuevo para la salida estática (por defecto: <fork>/docs).",
    )
    return parser.parse_args(argv)


def main(argv=None):
    global DOCS, AUDIO_POR_LECCION
    avisos.clear()
    entradas_requeridas_faltantes.clear()
    args = argumentos(argv)
    DOCS = os.path.abspath(args.output)
    if os.path.exists(DOCS):
        raise FileExistsError(
            "Refusing to overwrite existing output: %s. Use a new --output directory." % DOCS)

    manifiesto = json.load(open(os.path.join(AQUI, "fuentes.json"), encoding="utf-8"))
    modulos = manifiesto["modulo"]
    AUDIO_POR_LECCION = manifiesto.get("audio_por_leccion", {})
    unidades_autor = manifiesto.get("unidades_autor", {})

    # ---- collect documents per module -----------------------------------
    plan = []          # ordered list of dicts
    mapa_paginas = {}  # logical path -> site-root-relative output path
    for m in modulos:
        logicals = []
        slugs_usados = set()
        if "dir" in m:
            d = m["dir"]
            for dp, dn, fn in os.walk(REPO):
                if "/.git" in dp or "/es-EC" in dp or "/docs" in dp:
                    continue
                for f in sorted(fn):
                    if f.endswith(".md"):
                        rel = os.path.relpath(os.path.join(dp, f), REPO)
                        if rel.startswith(d + os.sep):
                            logicals.append(rel.replace(os.sep, "/"))
            logicals.sort()
        else:
            logicals = list(m["files"])
        logicals = list(unidades_autor.get(m["id"], [])) + logicals

        lecciones = []
        for i, logical in enumerate(logicals, 1):
            fisico, traducido = cargar_fuente(logical)
            if not fisico:
                aviso("MISSING SOURCE: %s (%s)" % (logical, m["id"]))
                continue
            texto = open(fisico, encoding="utf-8").read()
            meta, cuerpo = frontmatter(texto)
            titulo = (meta.get("title") or primera_leyenda(cuerpo)
                      or titulo_legible(os.path.basename(logical)[:-3]))
            resumen = meta.get("summary", "")
            if not resumen:
                # first plain paragraph after the first heading
                sin_head = re.sub(r"^#.*$", "", cuerpo, flags=re.M)
                par = re.search(r"([^\n]{60,240})", sin_head)
                resumen = (par.group(1).strip() if par else "")
                resumen = re.sub(r"[*`\[\]()#]", "", resumen)[:180].strip()
            resumen = resumen.replace("guia-docente.md", "material docente no publicado")
            slug_base = os.path.basename(logical)[:-3]
            if slug_base.lower() == "readme":
                slug_base = "indice"
            slug = slug_base
            if slug in slugs_usados:
                padre = os.path.dirname(logical).replace("/", "-")
                padre = re.sub(r"[^a-zA-Z0-9-]+", "-", padre).strip("-").lower() or "raiz"
                slug = "%s--%s" % (slug_base, padre)
            contador = 2
            while slug in slugs_usados:
                slug = "%s-%d" % (slug_base, contador)
                contador += 1
            slugs_usados.add(slug)
            salida = "clase/%s/%s.html" % (m["slug"], slug)
            tipo = "lectura original"
            if logical.startswith("modulos/"):
                tipo = "introducción propia" if logical.endswith("README.md") else "evaluación estudiantil"
            lecciones.append({
                "id": "%s.%d" % (m["id"], i),
                "logical": logical, "fisico": fisico, "traducido": traducido,
                "titulo": titulo, "resumen": resumen, "slug": slug, "tipo": tipo,
                "salida": salida, "modulo": m,
            })
            mapa_paginas[logical] = salida
        plan.append({"mod": m, "lecciones": lecciones})

    # directory links (e.g. ../system-design/)
    for m in modulos:
        if "dir" in m:
            DIRECTORIOS[m["dir"]] = "clase/%s/index.html" % m["slug"]
    mapa_paginas["recursos.md"] = "recursos.html"

    total = sum(len(p["lecciones"]) for p in plan)
    total_original = sum(1 for p in plan for lec in p["lecciones"] if lec["tipo"] == "lectura original")
    print("course items: %d (%d original readings)" % (total, total_original))

    # ---- create new output ------------------------------------------------
    os.makedirs(os.path.join(DOCS, "assets"))

    # ---- render lessons --------------------------------------------------
    orden = []   # flat list for prev/next + search index
    indice_busqueda = []
    for p in plan:
        m = p["mod"]
        for lec in p["lecciones"]:
            cuerpo_html = open(lec["fisico"], encoding="utf-8").read()
            _, md_body = frontmatter(cuerpo_html)
            html = pandoc_a_html(md_body)
            html = post_proceso(html)
            rotos = []
            html = reescribir(html, lec["logical"], lec["salida"], mapa_paginas, rotos)
            for r in rotos:
                aviso("BROKEN LINK in %s -> %s" % (r[0], r[1]))
            toc = extraer_indice(html)

            # prev / next
            orden.append(lec)
            idx = len(orden) - 1
            previo = orden[idx - 1] if idx > 0 else None
            sig = None  # filled after loop? -> compute from plan order below

            lec["_html"] = html
            lec["_toc"] = toc
            lec["_idx"] = idx
            indice_busqueda.append({
                "t": lec["titulo"], "s": resumen_de(lec), "m": m["id"] + " " + m["nombre"],
                "u": lec["salida"],
            })

    # prev/next links (relative between two output pages)
    for i, lec in enumerate(orden):
        lec["prev"] = orden[i - 1] if i > 0 else None
        lec["next"] = orden[i + 1] if i + 1 < len(orden) else None

    claves_leccion = [lec["salida"] for lec in orden]
    preparar_audios(orden)

    for lec in orden:
        escribir_leccion(lec, total, claves_leccion)

    # ---- module index pages ---------------------------------------------
    for p in plan:
        escribir_modulo(p, mapa_paginas, total, claves_leccion)

    # ---- resources + home ------------------------------------------------
    escribir_recursos(mapa_paginas, total, claves_leccion)
    escribir_home(plan, total, total_original, claves_leccion)

    # ---- static assets ---------------------------------------------------
    shutil.copy(os.path.join(AQUI, "estilo.css"), os.path.join(DOCS, "assets", "estilo.css"))
    shutil.copy(os.path.join(AQUI, "app.js"), os.path.join(DOCS, "assets", "app.js"))
    mermaid_src = os.path.join(AQUI, "mermaid.min.js")
    if os.path.isfile(mermaid_src):
        shutil.copy(mermaid_src, os.path.join(DOCS, "assets", "mermaid.min.js"))
    else:
        aviso("MISSING ASSET: sitio/mermaid.min.js (diagrams will show as text)")

    if os.path.isdir(IMG_ORIG):
        shutil.copytree(IMG_ORIG, os.path.join(DOCS, "img"))
    else:
        aviso("MISSING DIR: img")

    for extra in ("LICENSE", "NOAI-ADDENDUM.md", "CONTRIBUTING.md", "SECURITY.md"):
        src = os.path.join(REPO, extra)
        if os.path.isfile(src):
            shutil.copy(src, os.path.join(DOCS, extra))
        else:
            aviso("MISSING FILE: " + extra)

    with open(os.path.join(DOCS, ".nojekyll"), "w", encoding="utf-8") as f:
        f.write("")

    json.dump(indice_busqueda, open(os.path.join(DOCS, "assets", "buscar-index.json"),
                                    "w", encoding="utf-8"), ensure_ascii=False)

    # ---- verification ----------------------------------------------------
    rotos, imgs_faltan = verificar(plan, total)
    fallar_si_defectos(rotos, imgs_faltan)

    print("\n=== warnings: %d ===" % len(avisos))
    for a in avisos[:60]:
        print(" -", a)
    if len(avisos) > 60:
        print(" ... and %d more" % (len(avisos) - 60))
    fallar_si_faltan_entradas_requeridas(entradas_requeridas_faltantes)


def resumen_de(lec):
    return lec.get("resumen", "")


# --------------------------------------------------------------------------
# Page writers
# --------------------------------------------------------------------------

def escribir_leccion(lec, total, claves_leccion):
    m = lec["modulo"]
    toc = lec["_toc"]
    indice_html = ""
    if toc:
        items = "".join(
            '<li class="h%s"><a href="#%s">%s</a></li>'
            % (t["n"], t["id"], plantillas._e(t["t"])) for t in toc)
        indice_html = ('<nav class="indice" aria-label="Índice de la lección">'
                       '<div class="indice-t">En esta lección</div><ul>%s</ul></nav>' % items)

    nav = ""
    if lec["prev"]:
        nav += ('<a href="%s"><span class="et">← Anterior</span>%s</a>'
                % (salida_rel(lec["salida"], lec["prev"]["salida"]),
                   plantillas._e(lec["prev"]["titulo"])))
    if lec["next"]:
        nav += ('<a class="sig" href="%s"><span class="et">Siguiente →</span>%s</a>'
                % (salida_rel(lec["salida"], lec["next"]["salida"]),
                   plantillas._e(lec["next"]["titulo"])))
    nav_html = '<div class="paginacion">%s</div>' % nav if nav else ""

    audio_html = ""
    audio = AUDIO_POR_LECCION.get(lec["logical"])
    if audio and lec["logical"] in AUDIO_DISPONIBLE:
        audio_html = (
            '<section class="audio-leccion" aria-label="Audio de la lección">'
            '<h2>%s</h2><p>%s</p><audio controls preload="metadata">'
            '<source src="%smedia/%s" type="audio/mp4">'
            'Tu navegador no puede reproducir este audio.</audio></section>'
            % (plantillas._e(audio.get("titulo", "Audio en español")),
               plantillas._e(audio.get("descripcion", "Escucha esta lección cuando te resulte útil.")),
               prefijo(lec["salida"]), plantillas._e(os.path.basename(audio["archivo"]))))

    contenido = (
        '<div class="articulo">'
        + indice_html
        + '<article class="cuerpo">'
        + '<div class="migas"><a href="%sindex.html">Inicio</a><span>/</span>'
          '<a href="%s">%s</a><span>/</span><span>%s</span></div>'
        % (prefijo(lec["salida"]), salida_rel(lec["salida"], "clase/%s/index.html" % m["slug"]),
           plantillas._e(m["id"] + " " + m["nombre"]), plantillas._e(lec["titulo"]))
        + ('<p class="tipo-contenido">%s</p>' % plantillas._e(lec["tipo"]))
        + lec["_html"]
        + audio_html
        + '<button class="leido-btn" type="button" data-leido-id="%s">Marcar como leída</button>' % lec["salida"]
        + nav_html
        + '</article></div>'
    )

    extra = ""
    if '<pre class="mermaid">' in lec["_html"]:
        extra = '<script src="%sassets/mermaid.min.js" defer></script>' % prefijo(lec["salida"])
    desc = lec["resumen"] or ("%s — %s" % (lec["titulo"], m["nombre"]))
    pagina = plantillas.pagina(
        "%s · %s" % (lec["titulo"], m["id"] + " " + m["nombre"]),
        desc, contenido, prefijo(lec["salida"]),
        otype="article", extra=extra, base_js=json.dumps(prefijo(lec["salida"])),
        total=total, claves_leccion=claves_leccion)
    # data-pagina on <body> for progress tracking
    pagina = pagina.replace("<body>", '<body data-pagina="%s">' % lec["salida"], 1)

    salida_fs = os.path.join(DOCS, *lec["salida"].split("/"))
    os.makedirs(os.path.dirname(salida_fs), exist_ok=True)
    open(salida_fs, "w", encoding="utf-8").write(pagina)


def salida_rel(desde, hacia):
    return posixpath.relpath(hacia, posixpath.dirname(desde) or ".")


def prefijo(pagina_salida):
    d = posixpath.dirname(pagina_salida)
    if not d:
        return ""
    return "../" * len(d.split("/"))


def escribir_modulo(p, mapa_paginas, total, claves_leccion):
    m = p["mod"]
    lecciones = p["lecciones"]
    salida = "clase/%s/index.html" % m["slug"]
    filas = []
    for i, lec in enumerate(lecciones, 1):
        filas.append(
            '<li><a class="leccion-link" href="%s" data-lesson="%s">'
            '<span class="n">%02d</span><span>%s <em>%s</em></span>'
            '<span class="ok"></span></a></li>'
            % (salida_rel(salida, lec["salida"]), lec["salida"], i,
               plantillas._e(lec["titulo"]), plantillas._e(lec["tipo"])))
    if not lecciones:
        filas.append('<li><div class="leccion-link"><span class="n">—</span>'
                     '<span>Módulo puente: el repositorio no tiene documentos fuente '
                     'de fundamentos de IA. El material propio se entrega como '
                     'unidad independiente (ver curriculo/diseno-curricular.md).</span>'
                     '</div></li>')

    contenido = (
        '<div class="envoltura mod-cab">'
        + '<div class="migas"><a href="%sindex.html">Inicio</a><span>/</span><span>%s</span></div>'
          % (prefijo(salida), plantillas._e(m["id"]))
        + '<h1>%s %s</h1><p>%s</p><p class="nota-ruta">La introducción y la evaluación son material pedagógico propio; las demás rutas son lecturas del repositorio original o su traducción disponible.</p>' % (m["icono"], plantillas._e(m["nombre"]), plantillas._e(m["desc"]))
        + '<div class="mod-stats"><span class="chip">%d lecciones</span>'
          '<span class="chip">%s</span></div>'
          % (len(lecciones), plantillas._e("Módulo " + m["id"][-2:]))
        + '</div>'
        + '<div class="envoltura"><ul class="lista-lessons">%s</ul></div>' % "".join(filas)
    )
    pagina = plantillas.pagina(
        "%s %s — %s" % (m["id"], m["nombre"], plantillas.SITE_NAME),
        m["desc"], contenido, prefijo(salida), base_js=json.dumps(prefijo(salida)),
        total=total, claves_leccion=claves_leccion)
    ruta = os.path.join(DOCS, *salida.split("/"))
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    open(ruta, "w", encoding="utf-8").write(pagina)


def escribir_home(plan, total, total_original, claves_leccion):
    tarjetas = []
    for p in plan:
        m = p["mod"]
        n = len(p["lecciones"])
        estado = ("%d lecciones" % n) if n else "material propio"
        tarjetas.append(
            '<a class="tarjeta" href="clase/%s/index.html">'
            '<span class="tarjeta-cab"><span class="tarjeta-id">%s</span>'
            '<span class="tarjeta-ico">%s</span><h3>%s</h3></span>'
            '<p>%s</p><span class="tarjeta-meta"><span>%s</span></span></a>'
            % (m["slug"], m["id"], m["icono"], plantillas._e(m["nombre"]),
               plantillas._e(m["desc"]), estado))

    contenido = (
        '<section class="hero"><div class="hero-in">'
        '<span class="eyebrow">es-EC · 12 módulos · %d lecciones</span>' % total
        + '<h1>Arquitectura de software <em>e IA</em>, en español</h1>'
        + '<p>Academia personalizada construida sobre <strong>awesome-ai-architect</strong>: '
          'material pedagógico propio en español junto con lecturas originales y traducciones parciales disponibles, con '
          'seguimiento de lectura que se guarda en tu navegador.</p>'
        + '<div class="hero-cta">'
        + '<a class="btn" href="clase/00-panorama/index.html">Empezar por el módulo 00</a>'
        + '<a class="btn btn-fantasma" href="#temario">Ver el temario</a>'
        + '</div>'
        + '<div class="progreso-caja"><strong>Tu progreso · '
          '<span class="progreso-num">—</span></strong>'
        + '<div class="progreso-pista"><div class="progreso-relleno"></div></div></div>'
        + '</div></section>'

        + '<section class="seccion" id="temario"><div class="envoltura">'
        + '<h2>Temario</h2><p>Los nombres de módulo son los del brief original; '
          'cada tarjeta abre sus rutas de estudio. Las %d lecturas originales no se declaran como traducción completa.</p>' % total_original
        + '<div class="modulos">%s</div></div></section>' % "".join(tarjetas)

        + '<section class="seccion" id="como"><div class="envoltura">'
        + '<h2>Cómo funciona</h2>'
        + '<div class="pasos">'
        + '<div class="paso"><span class="paso-num">01</span><h3>Lee en orden o salta</h3>'
          '<p>12 módulos con prerrequisitos explícitos. Puedes seguir el hilo completo '
          'o abrir solo la lección que necesitas.</p></div>'
        + '<div class="paso"><span class="paso-num">02</span><h3>Marca lo que lees</h3>'
          '<p>Cada lección tiene un botón de “leída”; el progreso vive solo en tu '
          'navegador, sin cuentas ni servicios externos.</p></div>'
        + '<div class="paso"><span class="paso-num">03</span><h3>Busca al instante</h3>'
          '<p>⌘K (o Ctrl+K) abre el buscador sobre las %d lecciones, por título, '
          'módulo y resumen.</p></div>' % total
        + '<div class="paso"><span class="paso-num">04</span><h3>Diagramas incluidos</h3>'
          '<p>Los 109 diagramas Mermaid del repositorio se renderizan en tu navegador, '
          'sin conexión a CDNs.</p></div>'
        + '</div></div></section>'

        + '<section class="seccion" id="repositorio"><div class="envoltura">'
        + '<h2>Repositorio y licencia</h2>'
        + '<p>Contenido derivado de <a href="https://github.com/Alexey-Popov/awesome-ai-architect">'
          'Alexey-Popov/awesome-ai-architect</a> (MIT). Esta traducción y el material '
          'pedagógico propio en español (es-EC) se distribuyen bajo la misma licencia. '
          'El repositorio original añade un <a href="NOAI-ADDENDUM.md">NOAI Addendum</a> '
          'que restringe el uso del contenido para entrenar modelos; este sitio lo '
          'respeta y lo enlaza.</p>'
        + '<div class="hero-cta"><a class="btn btn-fantasma" href="LICENSE">Ver licencia MIT</a>'
        + '<a class="btn btn-fantasma" href="NOAI-ADDENDUM.md">Ver NOAI Addendum</a>'
        + '<a class="btn btn-fantasma" href="recursos.html">Recursos para practicar</a>'
        + '<a class="btn btn-fantasma" href="https://github.com/statick88/awesome-ai-architect">'
          'Fork en GitHub</a></div>'
        + '</div></section>'
    )

    jsonld = {
        "@context": "https://schema.org",
        "@type": "Course",
        "name": plantillas.SITE_NAME,
        "description": "Academia personalizada de arquitectura de software e IA en español (es-EC), con 12 módulos, %d rutas de estudio y %d lecturas del repositorio original." % (total, total_original),
        "inLanguage": "es-EC",
        "isAccessibleForFree": True,
        "provider": {"@type": "Organization",
                     "name": "awesome-ai-architect contributors",
                     "url": "https://github.com/Alexey-Popov/awesome-ai-architect"},
    }
    extra = '<script type="application/ld+json">%s</script>' % json.dumps(jsonld, ensure_ascii=False)

    pagina = plantillas.home(contenido, "", extra=extra, base_js='""', total=total,
                              claves_leccion=claves_leccion)
    open(os.path.join(DOCS, "index.html"), "w", encoding="utf-8").write(pagina)


def escribir_recursos(mapa_paginas, total, claves_leccion):
    """Render the curated es-EC resources page without treating it as a lesson."""
    fisico, _ = cargar_fuente("recursos.md")
    if not fisico:
        aviso("MISSING SOURCE: recursos.md")
        return
    texto = open(fisico, encoding="utf-8").read()
    meta, cuerpo = frontmatter(texto)
    titulo = meta.get("title") or primera_leyenda(cuerpo) or "Recursos"
    html = post_proceso(pandoc_a_html(cuerpo))
    rotos = []
    html = reescribir(html, "recursos.md", "recursos.html", mapa_paginas, rotos)
    for logical, href in rotos:
        aviso("BROKEN LINK in %s -> %s" % (logical, href))
    contenido = ('<div class="articulo"><article class="cuerpo">'
                 '<div class="migas"><a href="index.html">Inicio</a><span>/</span><span>Recursos</span></div>'
                 '<p class="tipo-contenido">recursos complementarios</p>%s</article></div>' % html)
    pagina = plantillas.pagina(titulo, "Recursos complementarios para practicar.", contenido,
                               "", extra="", base_js='""', total=total,
                               claves_leccion=claves_leccion)
    open(os.path.join(DOCS, "recursos.html"), "w", encoding="utf-8").write(pagina)


# --------------------------------------------------------------------------
# Verification
# --------------------------------------------------------------------------

def verificar(plan, total):
    rotos = []
    imgs_faltan = []
    archivos = set()
    for dp, dn, fn in os.walk(DOCS):
        for f in fn:
            archivos.add(os.path.relpath(os.path.join(dp, f), DOCS))

    paginas = [a for a in archivos if a.endswith(".html")]
    for rel in paginas:
        texto = open(os.path.join(DOCS, rel), encoding="utf-8").read()
        base = posixpath.dirname(rel)
        for attr in ("href", "src"):
            for m in re.finditer(r'%s="([^"]+)"' % attr, texto):
                u = m.group(1)
                if u.startswith(("http://", "https://", "mailto:", "#", "data:")):
                    continue
                ruta = u.split("#", 1)[0]
                if not ruta:
                    continue
                dest = posixpath.normpath(posixpath.join(base, ruta))
                if dest not in archivos:
                    (imgs_faltan if ruta.lower().endswith(EXT_IMG) else rotos).append(
                        "%s -> %s" % (rel, u))

    print("html pages: %d" % len(paginas))
    print("broken internal links: %d" % len(rotos))
    for r in rotos[:20]:
        print("   ", r)
    print("missing images: %d" % len(imgs_faltan))
    for r in imgs_faltan[:20]:
        print("   ", r)
    print("total lessons rendered: %d" % total)
    return rotos, imgs_faltan


def fallar_si_defectos(enlaces_rotos, imagenes_faltantes):
    """Exit non-zero when the generated site has broken local references."""
    if enlaces_rotos or imagenes_faltantes:
        print("validation failed: generated site contains broken local references", file=sys.stderr)
        raise SystemExit(1)


def fallar_si_faltan_entradas_requeridas(entradas_faltantes):
    """Exit non-zero when a configured publication input is unavailable."""
    if entradas_faltantes:
        print("validation failed: generated site has missing configured inputs", file=sys.stderr)
        raise SystemExit(1)


def preparar_audios(lecciones):
    """Package configured lesson audio only for lessons included in this build."""
    global AUDIO_DISPONIBLE
    AUDIO_DISPONIBLE = set()
    activos = {lec["logical"] for lec in lecciones}
    for logical, audio in AUDIO_POR_LECCION.items():
        if logical not in activos:
            continue
        relativo = audio.get("archivo", "")
        fuente = os.path.abspath(os.path.join(REPO, relativo))
        if not relativo or os.path.commonpath((REPO, fuente)) != REPO or not os.path.isfile(fuente):
            entrada_requerida_faltante("MISSING AUDIO: %s" % relativo)
            continue
        destino_dir = os.path.join(DOCS, "media")
        os.makedirs(destino_dir, exist_ok=True)
        shutil.copy2(fuente, os.path.join(destino_dir, os.path.basename(fuente)))
        AUDIO_DISPONIBLE.add(logical)


if __name__ == "__main__":
    main()
