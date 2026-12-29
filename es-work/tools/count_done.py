# -*- coding: utf-8 -*-
"""Cuenta los bloques ES ya traducidos de cada capitulo.
(done = bloques totales - lineas 'ES PLACEHOLDER'; cada bloque tiene exactamente
una linea ES).  Uso:  python -X utf8 es-work/tools/count_done.py [filtro]"""
import glob
import os
import sys

filtro = sys.argv[1] if len(sys.argv) > 1 else ""
patron = os.path.join("text", "chapters-psp-n7", "*.txt")

total = 0
filas = []
for path in sorted(glob.glob(patron)):
    name = os.path.basename(path)
    if filtro and filtro.lower() not in name.lower():
        continue
    with open(path, encoding="utf-8-sig", errors="replace") as fh:
        text = fh.read()
    n_blocks = len([b for b in text.split("\n\n") if b.strip()])
    with open(path, encoding="utf-8-sig", errors="replace") as fh:
        n_ph = sum(1 for line in fh if line.rstrip("\r\n") == "ES PLACEHOLDER")
    n_done = n_blocks - n_ph
    if n_done > 0:
        filas.append((name, n_done))
        total += n_done

for name, n in filas:
    print("%-18s %5d" % (name, n))
print("-" * 26)
print("%-18s %5d" % ("TOTAL", total))
