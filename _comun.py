# -*- coding: utf-8 -*-
"""
Piezas comunes de las páginas generadas de montai.es (servicios, sectores, Cáceres)
y de las estáticas (blog, privacidad, 404).

  · TOPBAR(actual)  cabecera idéntica a la de la portada (index.html la lleva en línea)
  · FOOTER          pie idéntico al de la portada
  · WA_ICON         símbolo SVG de WhatsApp (#wa-icon)
  · HEAD_COMUN      favicons, fuentes, CSS y analítica de Vercel
  · titulo_blog()   título de un artículo leído de su <h1>, para enlazarlo

Si cambias la cabecera o el pie, ejecuta después:
  python _cabecera_pie.py        (blog, privacidad y 404)
  python _generar-sectores.py
  python _generar-servicios.py
y cambia a mano los de index.html.
"""
import io, os, re
from urllib.parse import quote

AQUI = os.path.dirname(os.path.abspath(__file__))
WA = "https://wa.me/34676085750?text="
DOM = "https://www.montai.es"


def q(s):
    return quote(s, safe="")


WA_ICON = ('<svg style="display:none"><symbol id="wa-icon" viewBox="0 0 24 24" fill="currentColor">'
 '<path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/>'
 '</symbol></svg>')

SERVICIOS = [  # (url, nombre corto, nombre largo)
    ("/servicios/agentes-de-ia.html", "Agentes de IA", "Agentes de IA para WhatsApp"),
    ("/servicios/desarrollo-a-medida.html", "Desarrollo a medida", "Automatización y desarrollo a medida"),
    ("/servicios/consultoria-ia.html", "Consultoría", "Consultoría y estrategia de IA"),
    ("/servicios/formacion-ia.html", "Formación", "Formación y mentoría en IA"),
]
SECTORES = [  # (url, nombre)
    ("/sectores/ia-para-clinicas-dentales.html", "Clínicas dentales"),
    ("/sectores/ia-para-peluquerias-y-estetica.html", "Peluquerías y estética"),
    ("/sectores/ia-para-asesorias-y-despachos.html", "Asesorías y despachos"),
]


def TOPBAR(actual=None):
    items = [("/#servicios", "Servicios"), ("/#probar", "Pruébalo"), ("/#sectores", "Sectores"),
             ("/#formacion", "Formación"), ("/#sobre-nosotros", "Sobre nosotros"), ("/#faq", "Preguntas"),
             ("/blog/", "Blog"), ("/#contacto", "Contacto")]
    links = "\n".join('      <a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if t == actual else "", t)
                      for h, t in items)
    return ('<header class="topbar">\n  <div class="wrap topbar-in">\n'
            '    <a class="brand" href="/" aria-label="MontAI, inicio">Mont<i>AI</i></a>\n'
            '    <nav class="topnav" aria-label="Principal">\n%s\n    </nav>\n'
            '    <a class="top-cta" href="/#contacto">Hablemos →</a>\n  </div>\n</header>') % links


def FOOTER(base="/"):
    """base="/" en páginas interiores; base="" en la portada (anclas locales)."""
    a = lambda ancla: (base + ancla) if base else ancla
    serv = "\n".join('      <a href="%s">%s</a>' % (u, n) for u, n, _ in SERVICIOS)
    return ('<footer>\n  <div class="wrap foot">\n'
            '    <a class="brand" href="/" aria-label="MontAI, inicio">Mont<i>AI</i></a>\n'
            '    <a href="/agencia-ia-caceres.html">Agencia de IA en Cáceres · España</a>\n'
            '    <a class="foot-contact" href="https://wa.me/34676085750" target="_blank" rel="noopener">WhatsApp +34 676 08 57 50</a>\n'
            '    <a class="foot-contact" href="mailto:montai@montai.es">montai@montai.es</a>\n'
            '    <span>© <span id="year">2026</span> MontAI</span>\n'
            '    <nav aria-label="Servicios">\n%s\n      <a href="/blog/">Blog</a>\n    </nav>\n'
            '    <nav aria-label="Pie de página">\n'
            '      <a href="%s">Sobre nosotros</a>\n'
            '      <a href="%s">Contacto</a>\n'
            '      <a href="/privacidad.html#aviso-legal">Aviso legal</a>\n'
            '      <a href="/privacidad.html">Privacidad</a>\n'
            '    </nav>\n  </div>\n</footer>') % (serv, a("#sobre-nosotros"), a("#contacto"))


HEAD_COMUN = """<link rel="icon" href="/favicon.ico" sizes="any" />
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png" />
<link rel="apple-touch-icon" href="/apple-touch-icon.png" />
<link rel="manifest" href="/site.webmanifest" />
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,62..125,300..900;1,62..125,300..700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/montai.css" />
<script defer src="/_vercel/insights/script.js"></script>
<script defer src="/_vercel/speed-insights/script.js"></script>"""

REVEAL = """<script>
(function(){var e=document.querySelectorAll('.rv');
if(!('IntersectionObserver' in window)){e.forEach(function(x){x.classList.add('on')});return}
var o=new IntersectionObserver(function(en){en.forEach(function(x,i){if(x.isIntersecting){
setTimeout(function(){x.target.classList.add('on')},(i%3)*90);o.unobserve(x.target)}})},
{threshold:.12,rootMargin:'0px 0px -50px 0px'});e.forEach(function(x){o.observe(x)})})();
</script>"""


def titulo_blog(slug):
    """Título visible de un artículo (el texto de su <h1>)."""
    p = os.path.join(AQUI, "blog", slug + ".html")
    h = re.search(r"<h1[^>]*>(.*?)</h1>", io.open(p, encoding="utf-8").read(), re.S).group(1)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h)).strip()


def lista_enlaces(items):
    """items: [(url, titulo, descripcion)] -> <ul class="links">."""
    return "\n".join('      <li><a href="%s"><b>%s</b>%s</a></li>' % (u, t, ("<span>%s</span>" % d) if d else "")
                     for u, t, d in items)
