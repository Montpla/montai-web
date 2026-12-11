# -*- coding: utf-8 -*-
"""
Pone la cabecera y el pie comunes (_comun.py) en las páginas estáticas:
blog/*.html, privacidad.html y 404.html. Las generadas (sectores, servicios, Cáceres)
los toman de sus generadores; la portada los lleva en línea.

USO:  python _cabecera_pie.py
"""
import glob, io, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import AQUI, TOPBAR, FOOTER

os.chdir(AQUI)
for p in sorted(glob.glob("blog/*.html")) + ["privacidad.html", "404.html"]:
    s = io.open(p, encoding="utf-8").read()
    s, a = re.subn(r'<header class="topbar">.*?</header>', lambda m: TOPBAR("Blog" if p.startswith("blog/") else None), s, count=1, flags=re.S)
    s, b = re.subn(r"<footer>.*?</footer>", lambda m: FOOTER(), s, count=1, flags=re.S)
    if a != 1 or b != 1:
        sys.exit("No encuentro la cabecera o el pie en %s" % p)
    io.open(p, "w", encoding="utf-8").write(s)
    print("  OK  " + p)
