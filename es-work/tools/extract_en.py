# -*- coding: utf-8 -*-
"""Extrae las lineas EN numeradas de los capitulos indicados, a un fichero por capitulo."""
import io, os, sys

REPO = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL"
OUTD = r"C:\Users\Exexd\AppData\Local\Temp\opencode"

def blocks_of(path):
    raw = io.open(path, encoding="utf-8-sig").read()
    lines = [l.rstrip("\r") for l in raw.split("\n") if not l.startswith("//")]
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
    return blocks

for name in sys.argv[1:]:
    p = os.path.join(REPO, r"text\chapters-psp-n7", name)
    blocks = blocks_of(p)
    out = []
    npend = 0
    for i, b in enumerate(blocks, 1):
        if len(b) < 5:
            out.append("[%d] BLOQUE RARO (%d lineas)" % (i, len(b)))
            continue
        es = b[4]
        if es == "ES PLACEHOLDER":
            npend += 1
        out.append("[%d]" % i)
        out.append("EN: " + b[1])
        out.append("JP: " + b[0])
        out.append("")
    dst = os.path.join(OUTD, "en_" + name)
    io.open(dst, "w", encoding="utf-8").write("\n".join(out))
    print("%-16s bloques=%3d pendientes=%3d -> %s" % (name, len(blocks), npend, dst))
