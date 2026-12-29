# -*- coding: utf-8 -*-
"""Cuenta items del bloque ES de un script apply_esNN.py y opcional
compara con el extracto EN. Uso: python count_es.py apply_es25.py [extracto] [a b]"""
import io, re, sys

P = sys.argv[1]
src = io.open(P, encoding="utf-8").read()
block = src.split("ES = [", 1)[1].split("\n]", 1)[0]
items = re.findall(r'^\s*"(.*)",\s*# (\d+)', block, re.M)
nums = [int(c) for _, c in items]
print("items:", len(items), "nums ok:", nums == list(range(1, len(nums) + 1)))

if len(sys.argv) > 2:
    ext = sys.argv[2]
    en = [l[4:].rstrip("\n") for l in io.open(ext, encoding="utf-8") if l.startswith("EN: ")]
    print("EN:", len(en))
    if len(en) == len(items):
        a, b = int(sys.argv[3]), int(sys.argv[4])
        for i in range(a, b + 1):
            print("[%d]\n  EN: %s\n  ES: %s" % (i, en[i - 1], items[i - 1][0]))
