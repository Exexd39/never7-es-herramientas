#!/usr/bin/env python3
"""Escribe un byte (hex) en varias posiciones. Uso: bytes_fijos.py archivo byte pos [pos...]"""
import sys
b = bytearray(open(sys.argv[1], 'rb').read())
for p in sys.argv[3:]: b[int(p)] = int(sys.argv[2], 16)
open(sys.argv[1], 'wb').write(b)
