# -*- coding: utf-8 -*-
"""Reparacion de L1D3N_2: aplica los lotes apply_n7_01..05 por POSICION de bloque
(no por cuenta de placeholders). Idempotente: sobreescribe la 4a linea (ES) de cada
bloque en el rango de su lote. Preserva BOM, finales de linea y separadores exactos."""
import io, re, sys

CHAPTER = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D3N_2.txt"
DIR = r"C:\Users\Exexd\AppData\Local\Temp\opencode"
BATCHES = ["apply_n7_01.py", "apply_n7_02.py", "apply_n7_03.py",
           "apply_n7_04.py", "apply_n7_05.py"]


def load(script_path):
    src = io.open(script_path, encoding="utf-8").read()
    start = int(re.search(r"START\s*=\s*(\d+)", src).group(1))
    block = src.split("ES = [", 1)[1].split("\n]", 1)[0]
    items = re.findall(r'^\s*"(.*)",\s*#\s*(\d+)', block, re.M)
    nums = [int(c) for _, c in items]
    assert nums == list(range(1, len(nums) + 1)), "numeracion mala en " + script_path
    return start, [t for t, _ in items]


raw = open(CHAPTER, "rb").read()
bom = raw.startswith(b"\xef\xbb\xbf")
crlf = b"\r\n" in raw
text = raw.decode("utf-8-sig").replace("\r\n", "\n")

blocks = text.split("\n\n")
# mapa: numero de bloque global (1-based) -> indice en blocks (ignorando vacios)
index = [i for i, b in enumerate(blocks) if b.strip()]
print("bloques con contenido:", len(index))

stats = {"placeholder": 0, "reemplazada": 0}
for name in BATCHES:
    path = DIR + "\\" + name
    start, items = load(path)
    print("%s -> bloques %d..%d (%d items)" % (name, start, start + len(items) - 1, len(items)))
    if start + len(items) - 1 > len(index):
        print("ERROR: fuera de rango"); sys.exit(1)
    for k, txt_item in enumerate(items):
        bi = index[start - 1 + k]
        lines = blocks[bi].split("\n")
        non_comment = [i for i, l in enumerate(lines) if not l.startswith("//")]
        if len(non_comment) < 5:
            print("ERROR: bloque %d sin 5 lineas (tiene %d)" % (start + k, len(non_comment)))
            sys.exit(1)
        # estructura: 0 jp, 1 en, 2 cn, 3 ru, 4 es
        lines[non_comment[3]] = "RU PLACEHOLDER"          # restaurar (habia sido pisado)
        pos = non_comment[4]
        if lines[pos].rstrip("\r") == "ES PLACEHOLDER":
            stats["placeholder"] += 1
        else:
            stats["reemplazada"] += 1
        lines[pos] = txt_item
        blocks[bi] = "\n".join(lines)

out = "\n\n".join(blocks)
data = out.encode("utf-8")
if crlf:
    data = data.replace(b"\n", b"\r\n")
if bom:
    data = b"\xef\xbb\xbf" + data
open(CHAPTER, "wb").write(data)
print("OK. desde placeholder:", stats["placeholder"], "| sobreescribiendo:", stats["reemplazada"])
