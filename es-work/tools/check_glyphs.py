# -*- coding: utf-8 -*-
"""Cuenta caracteres usados en la linea ES de cada bloque que no estan en la tabla de glifos."""
import io, os, sys, collections

REPO = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL"
TAB = os.path.join(REPO, r"text\charset-tables\r11-en-font-table.txt")

tab = set()
for l in io.open(TAB, encoding="utf-8", errors="replace"):
    f = l.rstrip("\n").split("\t")
    if len(f) >= 3 and f[2]:
        tab.add(f[2])
print("glifos en tabla:", len(tab))

for name in sys.argv[1:]:
    p = os.path.join(REPO, r"text\chapters-psp-n7", name)
    raw = io.open(p, encoding="utf-8-sig").read().split("\n")
    lines = [l.rstrip("\r") for l in raw if not l.startswith("//")]

    # bloques: trozos separados por linea en blanco, 5 lineas c/u
    blocks = []
    cur = []
    for l in lines:
        if l.strip() == "":
            if cur:
                blocks.append(cur)
            cur = []
        else:
            cur.append(l)
    if cur:
        blocks.append(cur)

    miss = collections.Counter()
    total = 0
    nes = 0
    for b in blocks:
        if len(b) < 5:
            continue
        es = b[4]
        if es == "ES PLACEHOLDER":
            continue
        nes += 1
        for c in es:
            if c == "%":
                continue
            total += 1
            if c not in tab:
                miss[c] += 1
    print("%s: bloquesES=%d chars=%d faltan=%s" % (name, nes, total, dict(miss)))
