# -*- coding: utf-8 -*-
"""Fix L1D2A_7: acorta el bloque 40 (aviso de desborde) y ya no quedan guillemets."""
import sys

P = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D2A_7.txt"

raw = open(P, "rb").read()
bom = raw.startswith(b"\xef\xbb\xbf")
s = raw.decode("utf-8-sig")

s = s.replace("\u00ab", "\u201c").replace("\u00bb", "\u201d")

old = "Asiento con un \u201cs\u00ed, s\u00ed\u201d mientras le aparto suavemente la mano del brazo y le doy una palmadita en la espalda."
new = "Asiento mientras le aparto la mano del brazo y le palmeo la espalda."
print("old encontrado:", s.count(old))
if s.count(old) != 1:
    sys.exit(1)
s = s.replace(old, new)

data = s.encode("utf-8")
if bom:
    data = b"\xef\xbb\xbf" + data
open(P, "wb").write(data)
print("OK, len new =", len(new))
