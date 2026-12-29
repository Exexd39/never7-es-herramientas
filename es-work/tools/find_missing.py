# -*- coding: utf-8 -*-
import io, re, sys
P = sys.argv[1]
src = io.open(P, encoding="utf-8").read()
block = src.split("ES = [", 1)[1].split("\n]", 1)[0]
nums = [int(c) for c in re.findall(r',\s*# (\d+)\s*$', block, re.M)]
missing = [n for n in range(1, max(nums) + 2) if n not in nums]
print("faltan:", missing)
# muestra el contexto del fallo
for n in missing:
    i = block.find("# %d\n" % n)
    if i < 0:
        i = block.find("# %d\r" % n)
    print("--- contexto de #%d ---" % n)
    if i >= 0:
        print(block[max(0, i - 300):i + 60])
