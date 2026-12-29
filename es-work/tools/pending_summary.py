# -*- coding: utf-8 -*-
"""Resume los bloques pendientes por grupos de capitulo.
Uso: python -X utf8 es-work/tools/pending_summary.py"""
import glob
import os

groups = {}
files = {}
for path in sorted(glob.glob(os.path.join("text", "chapters-psp-n7", "*.txt"))):
    name = os.path.basename(path)
    with open(path, encoding="utf-8-sig", errors="replace") as fh:
        n = sum(1 for line in fh if line.rstrip("\r\n") == "ES PLACEHOLDER")
    if not n:
        continue
    base = name.replace(".txt", "")
    if base.startswith("USER") or base.startswith("TIPS"):
        g = "TIPS / USER (init.bin)"
    elif base.startswith("CURRY") or base.startswith("SCOTTAGE"):
        g = "Historias extra (CURRY, SCOTTAGE)"
    elif base.startswith("DC_"):
        g = "Finales DC / OMAME"
    elif "L1D5" in base or "L1D6" in base:
        g = "Capitulos L1D5 / L1D6"
    elif "L2D" in base:
        g = "Rutas L2D (dia 2 por personaje)"
    elif base.startswith("L1D4") or base == "L1D3N_3":
        g = "Siguiente: L1D3N_3 + L1D4"
    else:
        g = "Otros (" + base[:2] + "...)"
    groups[g] = groups.get(g, 0) + n
    files.setdefault(g, []).append("%s (%d)" % (base, n))

total = 0
for g in sorted(groups, key=lambda k: -groups[k]):
    print("== %s: %d" % (g, groups[g]))
    line = "   "
    for f in files[g]:
        if len(line) + len(f) + 2 > 100:
            print(line)
            line = "   "
        line += f + ", "
    if line.strip():
        print(line.rstrip(", "))
    total += groups[g]
print("=" * 30)
print("TOTAL PENDIENTE:", total)
