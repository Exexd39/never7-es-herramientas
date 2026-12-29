# -*- coding: utf-8 -*-
"""Diagnostica L1D3N_2: numero de placeholders y muestra los bloques dados."""
import io, sys

P = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D3N_2.txt"
s = io.open(P, encoding="utf-8-sig").read()
blocks = [b for b in s.split("\n\n") if b.strip()]
ph = 0
nums = []
for i, b in enumerate(blocks, 1):
    lines = [l for l in b.split("\n") if not l.startswith("//")]
    if len(lines) >= 4 and lines[3].rstrip("\r") == "ES PLACEHOLDER":
        ph += 1
        nums.append(i)
print("bloques:", len(blocks), "placeholders:", ph)

# rangos de placeholders
ranges = []
start = None
prev = None
for n in nums:
    if start is None:
        start = n
    elif n != prev + 1:
        ranges.append((start, prev))
        start = n
    prev = n
if start is not None:
    ranges.append((start, prev))
print("rangos placeholder:", ranges)

for i in [int(x) for x in sys.argv[1:]]:
    lines = [l for l in blocks[i - 1].split("\n") if not l.startswith("//")]
    print("=== bloque", i, "===")
    for l in lines:
        print("   ", l[:110])
