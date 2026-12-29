#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Herramientas del lote 23 (Comunes de Yuka) — reconstruida el 2026-12-22.

Subcomandos:
  dump CAP      Genera dump_CAP.txt  (formato: ID[ =dupN]|hablante|EN  /  ID #SHORT)
  map           Reconstruye global_en2es.json desde todos los capítulos ya aplicados
  unmatched CAP IDs del capítulo sin traducción global (regenera el dump si falta)
  merge CAP     Genera es-work/applied/es_CAP.py = globales + manual_CAP.py (manual manda)

Uso: python3 n7_tools.py <subcomando> [CAP]
"""
import sys, os, re, json

BASE = os.path.expanduser('~/Proyectos/never7-es-herramientas')
TXTDIR = os.path.join(BASE, 'text/chapters-psp-n7')
APPLIED = os.path.join(BASE, 'es-work/applied')
WORK = os.path.dirname(os.path.abspath(__file__))   # carpeta persistente de la herramienta
MAP = os.path.join(WORK, 'global_en2es.json')


def blocks_of(path):
    """Bloques = grupos de líneas no vacías (ignorando '//'), como apply_positional."""
    raw = open(path, 'rb').read()
    txt = raw.decode('utf-8-sig').replace('\r\n', '\n')
    lines = txt.split('\n')
    blocks, cur = [], []
    for i, l in enumerate(lines):
        if l.strip() == '':
            if cur:
                blocks.append(cur)
                cur = []
        elif not l.startswith('//'):
            cur.append(i)
    if cur:
        blocks.append(cur)
    return lines, blocks


def speaker_of(jp):
    m = re.match(r'^(.+?)「', jp)
    return m.group(1) if m else ''


def dump_path(cap):
    return os.path.join(WORK, f'dump_{cap}.txt')


def cmd_dump(cap):
    lines, blocks = blocks_of(os.path.join(TXTDIR, cap + '.txt'))
    seen, out, ndup = {}, [], 0
    for k, b in enumerate(blocks):
        if len(b) < 5:
            out.append(f'{k} #SHORT')
            continue
        jp, en = lines[b[0]], lines[b[1]]
        sp = speaker_of(jp)
        if en and en in seen:
            out.append(f'{k} =dup{seen[en]}|{sp}|{en}')
        else:
            if en:
                seen[en] = k
            ndup += 1
            out.append(f'{k}|{sp}|{en}')
    p = dump_path(cap)
    open(p, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print(f'{p}: {len(out)} lineas, {ndup} sin dup')


def cmd_map():
    # Exclusiones: textos EN==ES (contienen los 23 no traducidos; los
    # 232 legitimos se re-traducen a mano si aparecen — mas seguro)
    m = {}
    for fn in sorted(os.listdir(TXTDIR)):
        if not fn.endswith('.txt'):
            continue
        lines, blocks = blocks_of(os.path.join(TXTDIR, fn))
        for b in blocks:
            if len(b) < 5:
                continue
            en, es = lines[b[1]], lines[b[4]]
            if not en.strip() or not es.strip() or es.rstrip().endswith('PLACEHOLDER'):
                continue
            if en.strip() == es.strip():
                continue
            m[en] = es
    with open(MAP, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=0)
    print(f'pares EN->ES: {len(m)}')


def ensure_dump(cap):
    p = dump_path(cap)
    if not os.path.exists(p):
        cmd_dump(cap)
    return p


def iter_blocks(cap):
    """Yield (k, es_dup, en) para cada línea del dump."""
    for l in open(ensure_dump(cap), encoding='utf-8'):
        l = l.rstrip('\n')
        m = re.match(r'^(\d+)( =dup\d+)?\|(.*)$', l)
        if not m:
            continue  # #SHORT
        rest = m.group(3)
        en = rest.split('|', 1)[1] if '|' in rest else rest
        yield int(m.group(1)), bool(m.group(2)), en


def cmd_unmatched(cap):
    m = json.load(open(MAP, encoding='utf-8'))
    out, ndup = [], 0
    for k, dup, en in iter_blocks(cap):
        if dup:
            continue
        ndup += 1
        if en not in m:
            out.append(f'{k}|{en}')
    print(f'# {cap}: {len(out)} bloques sin traduccion global (de {ndup})')
    for l in out:
        print(l)


def cmd_merge(cap):
    g = json.load(open(MAP, encoding='utf-8'))
    ns = {}
    exec(open(os.path.join(WORK, f'manual_{cap}.py'), encoding='utf-8').read(), ns)
    man = ns['ES']
    ES, missing, nman = {}, [], 0
    for k, dup, en in iter_blocks(cap):
        if dup:
            continue
        if k in man:
            ES[k] = man[k]
            nman += 1
        elif en in g:
            ES[k] = g[en]
        else:
            missing.append(k)
    if missing:
        print('FALTAN traducciones para claves:', missing)
        sys.exit(1)
    dst = os.path.join(APPLIED, f'es_{cap}.py')
    with open(dst, 'w', encoding='utf-8') as f:
        f.write('FILL_DUPES = True\nES = {\n')
        for k in sorted(ES):
            f.write(f'{k}: {json.dumps(ES[k], ensure_ascii=False)},\n')
        f.write('}\n')
    print(f'--- {dst}: {len(ES)} bloques ({nman} manuales, {len(ES)-nman} globales)')


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ('dump', 'map', 'unmatched', 'merge'):
        print(__doc__)
        sys.exit(1)
    cmd = sys.argv[1]
    if cmd == 'map':
        cmd_map()
    else:
        if len(sys.argv) < 3:
            print(f'{cmd} requiere CAP')
            sys.exit(1)
        {'dump': cmd_dump, 'unmatched': cmd_unmatched, 'merge': cmd_merge}[cmd](sys.argv[2])


if __name__ == '__main__':
    main()
