#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verificación del manual de un capítulo. SOLO imprime IDs y categorías (sin contenido).

Uso: python3 verificar.py CAP [manual1.py manual2.py ...]
Por defecto lee manual_CAP.py; si hay varios, los une por orden.
Comprueba: cobertura (faltan/extra), caracteres prohibidos, códigos %K/%N,
números, nombres propios, comillas/paréntesis, silencios y ratio de longitud.
"""
import re, sys, os, subprocess

WORK = os.path.dirname(os.path.abspath(__file__))
NAMES = [
    'Makoto', 'Kurumi', 'Yuka', 'Saki', 'Haruka', 'Okuhiko', 'Izumi', 'Saki',
    'Lunabeach', 'Moon Beach', 'Mako-tan', 'Kurumilk', 'Ishihara', 'Kawashima',
    'Schrödy', 'Nin Nin', 'Castor', 'Pollux', 'Zeus', 'Leda', 'Leo', 'Virgo',
    'Cancer', 'Gemini', 'Aries', 'Hercules', 'Nemea', 'Sparta', 'Lunatic',
]


def load_manual(paths):
    ES = {}
    for p in paths:
        ns = {}
        exec(open(p, encoding='utf-8').read(), ns)
        dup = set(ES) & set(ns['ES'])
        if dup:
            print('CLAVES DUPLICADAS entre manuales:', sorted(dup)[:20])
        ES.update(ns['ES'])
    return ES


def main():
    cap = sys.argv[1]
    paths = sys.argv[2:] or [os.path.join(WORK, f'manual_{cap}.py')]
    man = load_manual(paths)

    out = subprocess.run([sys.executable, os.path.join(WORK, 'n7_tools.py'),
                          'unmatched', cap], capture_output=True, text=True).stdout
    unmatched, ndup = set(), 0
    for l in out.splitlines():
        m = re.match(r'^(\d+)\|', l)
        if m:
            unmatched.add(int(m.group(1)))
    m0 = re.search(r'\(de (\d+)\)', out)
    if m0:
        ndup = int(m0.group(1))

    print(f'manual: {len(man)} claves | unmatched: {len(unmatched)} (de {ndup})')
    print('faltan:', sorted(unmatched - set(man)))
    print('extra:', sorted(set(man) - unmatched))

    dump = open(os.path.join(WORK, f'dump_{cap}.txt'), encoding='utf-8').read().splitlines()
    issues = []
    for l in dump:
        m = re.match(r'^(\d+)(?: =dup\d+)?\|(.*)$', l)
        if not m:
            continue
        eid = int(m.group(1))
        if eid not in unmatched:
            continue
        parts = m.group(2).split('|', 1)
        en = parts[1] if len(parts) > 1 else parts[0]
        es = man.get(eid, '')
        if not es:
            continue
        if re.findall(r'%[A-Z]', en) != re.findall(r'%[A-Z]', es):
            issues.append((eid, 'CODE'))
        if re.findall(r'\b\d+\b', en) != re.findall(r'\b\d+\b', es):
            issues.append((eid, 'NUM', re.findall(r'\b\d+\b', en), re.findall(r'\b\d+\b', es)))
        for n in NAMES:
            if re.search(r'\b' + re.escape(n) + r'\b', en) and not re.search(r'\b' + re.escape(n) + r'\b', es):
                issues.append((eid, 'NAME-MISSING', n))
            if re.search(r'\b' + re.escape(n) + r'\b', es) and not re.search(r'\b' + re.escape(n) + r'\b', en):
                issues.append((eid, 'NAME-EXTRA', n))
        for ch, lab in [('—', 'EM-DASH'), ('Á', 'A-MAY'), ('É', 'E-MAY'), ('Í', 'I-MAY'),
                        ('Ó', 'O-MAY'), ('Ú', 'U-MAY'), ('Ñ', 'N-MAY'), ('Ü', 'U-MAY-DIA'),
                        ('«', 'GUIL'), ('»', 'GUIL')]:
            if ch in es:
                issues.append((eid, 'FORBIDDEN', lab))
        for a in ['(', ')', '“', '”']:
            if en.count(a) != es.count(a):
                issues.append((eid, 'PUNT', a, en.count(a), es.count(a)))
        if en and not re.fullmatch(r'\.{3,}', es.strip()):
            r = len(es) / len(en)
            if r < 0.45 or r > 2.2:
                issues.append((eid, 'RATIO', round(r, 2)))
        en_dots = len(re.findall(r'\.{3,}', en))
        es_dots = len(re.findall(r'\.{3,}', es))
        if en_dots and not es_dots:
            issues.append((eid, 'SILENCIO'))

    for i in issues:
        print(i)
    print('total problemas:', len(issues))


if __name__ == '__main__':
    main()
