# -*- coding: utf-8 -*-
"""Revisa caracteres inesperados en el bloque ES de un apply_esNN.py."""
import io, sys

P = sys.argv[1]
s = io.open(P, encoding="utf-8").read()
b = s.split("ES = [", 1)[1].split("\n]", 1)[0]
ok = set("áéíóúñ¿¡“”―〜♪%.,;:!?()[]-/\n\r ")
bad = sorted(set(ch for ch in b if ord(ch) > 127 and ch not in ok))
print("inesperados:", bad if bad else "ninguno")
