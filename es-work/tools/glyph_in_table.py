# -*- coding: utf-8 -*-
"""Comprueba si un caracter esta en la tabla de glifos. Uso: python glyph_in_table.py <chars>"""
import io, sys

TBL = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\charset-tables\r11-en-font-table.txt"
chars = sys.argv[1]
table = set()
for line in io.open(TBL, encoding="utf-8", errors="replace"):
    parts = line.rstrip("\n").split("\t")
    if len(parts) >= 3:
        for ch in parts[2]:
            table.add(ch)
for ch in chars:
    print(repr(ch), "0x%04X" % ord(ch), "EN TABLA:" , ch in table)
