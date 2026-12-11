# -*- coding: utf-8 -*-
"""
Regenera sitemap.xml con todas las páginas públicas de montai.es.

Fecha (lastmod) de cada URL:
  · Artículos del blog: su "dateModified" del JSON-LD (la fecha del CONTENIDO, no la de
    un cambio de cabecera o pie). Si actualizas un artículo, sube su dateModified.
  · Índice del blog: la fecha del artículo más reciente.
  · Resto: el último commit que tocó el archivo, u hoy si tiene cambios sin subir.

USO:  python _generar-sitemap.py    (después de añadir o cambiar páginas)
"""
import datetime, glob, io, os, re, subprocess

AQUI = os.path.dirname(os.path.abspath(__file__))
DOM = "https://www.montai.es"
HOY = datetime.date.today().isoformat()
os.chdir(AQUI)


def fecha_git(p):
    if subprocess.run(["git", "status", "--porcelain", "--", p], capture_output=True, text=True).stdout.strip():
        return HOY
    f = subprocess.run(["git", "log", "-1", "--format=%cs", "--", p], capture_output=True, text=True).stdout.strip()
    return f or HOY


def fecha_articulo(p):
    m = re.search(r'"dateModified":\s*"(\d{4}-\d{2}-\d{2})', io.open(p, encoding="utf-8").read())
    return m.group(1) if m else fecha_git(p)


urls = []  # (ruta, archivo, lastmod, changefreq, priority)
urls.append(("/", "index.html", fecha_git("index.html"), "weekly", "1.0"))
for p in sorted(glob.glob("servicios/*.html")):
    urls.append(("/" + p, p, fecha_git(p), "monthly", "0.9"))
urls.append(("/agencia-ia-caceres.html", "agencia-ia-caceres.html", fecha_git("agencia-ia-caceres.html"), "monthly", "0.9"))
for p in sorted(glob.glob("sectores/*.html")):
    urls.append(("/" + p, p, fecha_git(p), "monthly", "0.8"))
arts = [(p, fecha_articulo(p)) for p in glob.glob("blog/*.html") if not p.endswith("index.html")]
arts.sort(key=lambda x: x[1], reverse=True)
urls.append(("/blog/", "blog/index.html", arts[0][1], "weekly", "0.8"))
for p, f in arts:
    urls.append(("/" + p, p, f, "monthly", "0.7"))
urls.append(("/privacidad.html", "privacidad.html", fecha_git("privacidad.html"), "yearly", "0.3"))

out = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for ruta, _, f, cf, pr in urls:
    out.append("  <url>\n    <loc>%s%s</loc>\n    <lastmod>%s</lastmod>\n    <changefreq>%s</changefreq>\n    <priority>%s</priority>\n  </url>"
               % (DOM, ruta, f, cf, pr))
out.append("</urlset>\n")
io.open("sitemap.xml", "w", encoding="utf-8").write("\n".join(out))
print("sitemap.xml: %d URL" % len(urls))
