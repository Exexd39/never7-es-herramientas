# -*- coding: utf-8 -*-
"""Cuenta los bloques pendientes (ES PLACEHOLDER) de cada capitulo.
Uso:  python -X utf8 es-work/tools/count_pending.py [filtro]
filtro opcional: substring del nombre, p. ej. "L1D3" o "L1D4".
Ejecutar desde la raiz del repo."""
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
        n = sum(1 for line in fh if line.rstrip("\r\n") == "ES PLACEHOLDER")
    if n:
        filas.append((name, n))
        total += n

for name, n in filas:
    print("%-18s %5d" % (name, n))
print("-" * 26)
print("%-18s %5d" % ("TOTAL", total))
