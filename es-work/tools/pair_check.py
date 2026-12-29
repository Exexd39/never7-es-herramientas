# -*- coding: utf-8 -*-
"""Pareo EN/ES por lote: python pair_check.py apply_batch.py extracto.txt START [a b]
START = numero de bloque global del primer item del lote."""
import io, re, sys

script = sys.argv[1]
ext = sys.argv[2]
start = int(sys.argv[3])

src = io.open(script, encoding="utf-8").read()
block = src.split("ES = [", 1)[1].split("\n]", 1)[0]
items = re.findall(r'^\s*"(.*)",\s*#\s*(\d+)', block, re.M)
nums = [int(c) for _, c in items]
print("items:", len(items), "nums ok:", nums == list(range(1, len(nums) + 1)))
m = re.search(r"START\s*=\s*(\d+)", src)
print("START en script:", m.group(1) if m else "AUSENTE", "(esperado", start, ")")

en = [l[4:].rstrip("\n") for l in io.open(ext, encoding="utf-8") if l.startswith("EN: ")]
print("EN total:", len(en))

if len(sys.argv) > 4:
    a, b = int(sys.argv[4]), int(sys.argv[5])
    for n in range(a, b + 1):
        i = n - start
        print("[%d]\n  EN: %s\n  ES: %s" % (n, en[n - 1], items[i][0]))
