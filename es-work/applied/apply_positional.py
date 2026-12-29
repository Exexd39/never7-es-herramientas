#!/usr/bin/env python3
"""Aplica traducciones ES por POSICIÓN de bloque (idempotente). Uso: apply_positional.py capitulo.txt traduccion.py"""
import sys, re, runpy
cap, tlf = sys.argv[1], sys.argv[2]
_m = runpy.run_path(tlf); ES = dict(_m['ES']); FILL = _m.get('FILL_DUPES', False)
raw = open(cap, 'rb').read()
bom = raw.startswith(b'\xef\xbb\xbf'); txt = raw.decode('utf-8-sig')
crlf = '\r\n' in txt; txt = txt.replace('\r\n', '\n')
lines = txt.split('\n')
# localizar bloques: grupos de líneas no vacías (ignorando //)
blocks = []; cur = []
for i, l in enumerate(lines):
    if l.strip() == '' :
        if cur: blocks.append(cur); cur = []
    elif not l.startswith('//'):
        cur.append(i)
if cur: blocks.append(cur)
errs = []
if FILL:
    en2es = {lines[blocks[k][1]]: v for k, v in sorted(ES.items())}
    for k, b in enumerate(blocks):
        if k not in ES and len(b) >= 5 and lines[b[1]] in en2es: ES[k] = en2es[lines[b[1]]]
    miss = [k for k, b in enumerate(blocks) if k not in ES and len(b) >= 5]
    if miss: errs.append(f'faltan bloques: {miss[:20]}')
code = re.compile(r'%(?:TS[0-9]{3}|[A-Z])')
for k, v in ES.items():
    b = blocks[k]
    if len(b) < 5: errs.append(f'bloque {k}: no tiene 5 líneas'); continue
    en = lines[b[1]]
    if code.findall(en) != code.findall(v): errs.append(f'bloque {k}: códigos distintos EN={code.findall(en)} ES={code.findall(v)}')
    if re.search(r'[«»—ÁÉÍÓÚ]', v): errs.append(f'bloque {k}: carácter prohibido')
    lines[b[4]] = v
if errs: print('\n'.join(errs)); sys.exit(1)
out = '\n'.join(lines)
if crlf: out = out.replace('\n', '\r\n')
open(cap, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + out.encode('utf-8'))
print(f'Aplicados {len(ES)} bloques en {cap}')
