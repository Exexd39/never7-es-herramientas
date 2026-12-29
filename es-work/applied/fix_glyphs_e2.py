# -*- coding: utf-8 -*-
"""Correcciones de glifos en lineas ES:
   - 'E' con acento mayuscula -> reescritura (la fuente no tiene acentos mayusculas)
   - '—' (U+2014) -> '―' (U+2015) (U+2014 no esta en la fuente)
Solo toca lineas ES exactas; las lineas EN/JP quedan intactas."""
import sys

D = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7" + "\\"

JOBS = [
    ("L1D1E_2.txt",
     "Él fue quien causó todo este lío.",
     "Fue él quien causó todo este lío."),
    ("L1D1E_1.txt",
     "—¿Eso fue déjà-vu? No...",
     "―¿Eso fue déjà-vu? No..."),
]

cache = {}
for fn, old, new in JOBS:
    if fn not in cache:
        raw = open(D + fn, "rb").read()
        cache[fn] = [raw.startswith(b"\xef\xbb\xbf"), raw.decode("utf-8-sig")]
    bom, txt = cache[fn]
    if txt.count(old) != 1:
        print("ERROR %s: %d coincidencias de %r" % (fn, txt.count(old), old[:40]))
        sys.exit(1)
    cache[fn][1] = txt.replace(old, new)

for fn, (bom, txt) in cache.items():
    data = txt.encode("utf-8")
    if bom:
        data = b"\xef\xbb\xbf" + data
    open(D + fn, "wb").write(data)
    print("OK:", fn)
