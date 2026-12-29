#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Valida un capítulo (o varios) con text/validar_es.py usando rutas relativas
a este repositorio. Uso: python3 validate_day5.py CAP1.txt CAP2.txt ..."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
TEXT = os.path.join(ROOT, 'text')
sys.path.insert(0, TEXT)
import validar_es as v

v.DIR = os.path.join(TEXT, 'chapters-psp-n7')
v.CHARSET = os.path.join(TEXT, 'charset-tables', 'r11-es-font-table.txt')
sys.argv = ['validar_es.py'] + sys.argv[1:]
v.main()
