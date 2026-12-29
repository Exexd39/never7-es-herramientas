#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audita es-work/applied/es_*.py buscando traducciones que siguen en inglés crudo.

  con_pipe=N   -> el valor es texto crudo del dump con prefijo de speaker: sin traducir.
  sin_traducir=N -> el valor ES es idéntico al EN. Revisar: frases largas = sin traducir;
                    onomatopeyas, nombres, '!!', '?' etc. = correcto dejarlos iguales.

Uso:
  python3 audit_es.py               # todos los capítulos
  python3 audit_es.py CAP1 CAP2     # solo esos capítulos (sin extensión)
"""
import glob, os, re, subprocess, sys, runpy

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)

caps = sys.argv[1:] or sorted(
    os.path.basename(p)[3:-3] for p in glob.glob('es-work/applied/es_*.py'))

bad_total = 0
for cap in caps:
    py = f'es-work/applied/es_{cap}.py'
    txt = f'text/chapters-psp-n7/{cap}.txt'
    if not os.path.exists(txt):
        print(f'SIN TXT: {cap}')
        continue
    out = subprocess.run(['python3', 'herramientas/traducir/dump.py', txt],
                         capture_output=True, text=True, env={**os.environ, 'REPO': '.'})
    en = {}
    for l in out.stdout.splitlines():
        m = re.match(r'^(\d+)(?: =dup(\d+))?\|([^|]*)\|(.*)$', l)
        if m:
            k = int(m.group(1))
            if m.group(2):
                continue
            en[k] = m.group(4)
        elif re.match(r'^(\d+) #SHORT', l):
            continue
    try:
        es = dict(runpy.run_path(py)['ES'])
    except Exception as e:
        print(f'ERROR py {cap}: {e}')
        continue
    same = [k for k, v in es.items() if k in en and v == en[k]]
    pipe = [k for k, v in es.items() if '|' in v]
    if same or pipe:
        bad_total += len(same) + len(pipe)
        print(f'{cap}: sin_traducir={len(same)} con_pipe={len(pipe)}  ej={same[:5]}')
print('=== TOTAL problemas:', bad_total, '===')
