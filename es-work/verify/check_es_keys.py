#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Compara un dump de capítulo con un es_*.py: claves faltantes o sobrantes.
Uso: python3 check_es_keys.py dump_CAP.txt es_CAP.py
Los bloques '=dupN' no se traducen (FILL_DUPES los rellena) y los '#SHORT'
son bloques de solo control sin línea EN/ES: ninguno debe estar en el dict."""
import re, ast, sys

dump_path, script_path = sys.argv[1], sys.argv[2]

d = open(dump_path, encoding='utf-8').read().splitlines()
blocks = {}
for l in d:
    m = re.match(r'^(\d+)(?: =dup\d+)?\|', l)
    if not m:
        m2 = re.match(r'^(\d+) #SHORT', l)
        if m2:
            blocks[int(m2.group(1))] = True  # bloque corto: no lleva línea EN/ES
        continue
    blocks[int(m.group(1))] = (' =dup' in l)

need = {k for k, v in blocks.items() if not v}
src = open(script_path, encoding='utf-8').read()
tree = ast.parse(src)
es = set()
for node in ast.walk(tree):
    if isinstance(node, ast.Assign) and any(getattr(t, 'id', '') == 'ES' for t in node.targets):
        es = {k.value for k in node.value.keys}

print('bloques totales:', len(blocks), '| max:', max(blocks))
print('faltan (EN real sin ES):', sorted(need - es))
print('sobran (ES sin bloque):', sorted(es - need))
