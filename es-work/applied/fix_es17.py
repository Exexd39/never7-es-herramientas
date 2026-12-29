# -*- coding: utf-8 -*-
"""Corrige apply_es17.py:
  1) elimina el item extra de la posicion 16 (EN condensa JP15/16 en 2 lineas,
     y yo escribi 3);
  2) anade el bloque EN146 que faltaba;
  3) renumera los comentarios # N del bloque ES."""
import io, re

P = r"C:\Users\Exexd\AppData\Local\Temp\opencode\apply_es17.py"
src = io.open(P, encoding="utf-8").read()

head, tail = src.split("ES = [", 1)
block, rest = tail.split("\n]", 1)

lines = block.split("\n")
kept = []
found_extra = found_last = False
for ln in lines:
    if "vinimos aquí" in ln and "# 16" in ln:
        found_extra = True
        continue
    kept.append(ln)
    if "dolor de cabeza" in ln and "# 146" in ln:
        found_last = True
        kept.append(
            '    "(Haruka puede parecer fría a primera vista, pero quizá por dentro '
            'sea una chica amable y cariñosa...)",  # 147'
        )
assert found_extra, "no se encontro el item extra"
assert found_last, "no se encontro el ultimo item"

counter = iter(range(1, 10 ** 6))
block = "\n".join(kept)
block = re.sub(r'(,\s+# )\d+', lambda m: m.group(1) + str(next(counter)), block)

io.open(P, "w", encoding="utf-8", newline="").write(head + "ES = [" + block + "\n]" + rest)

items = re.findall(r'^\s*"(.*)",\s*# (\d+)', block, re.M)
nums = [int(c) for _, c in items]
print("items:", len(items), "numeracion ok:", nums == list(range(1, len(nums) + 1)))
