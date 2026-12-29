#!/usr/bin/env python3
"""Las historias extra sin traducir (texto japones) traen los nombres en ingles de la v0.3.
Los pasa a los de init.bin en español para que el juego los siga reconociendo.
Uso: nombres_user.py entrada.txt salida.txt   (formato de extract_scene_text)"""
import sys, os, re
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(RAIZ, 'py-src'))
import r11
def tabla(l):
    L = open(f'{RAIZ}/text/other-psp-n7-{l}/init.bin.utf8.txt', encoding='utf-8-sig').read().replace('\r', '').split('\n')
    return {m[1]: L[i+1] for i, x in enumerate(L[:-1]) if (m := re.match(r'^;(1[bc][\da-f]{2});', x)) and L[i+1][:1] not in ('', ';')}
en, es = tabla('en'), tabla('es')
N = {bytes(r11.str_to_r11_bytes(en[k])): bytes(r11.str_to_r11_bytes(es[k], 'es')) for k in en if k in es and en[k] != es[k]}
for a, b in (("Shark's Consciousness", '1c28'), ('Everyone but Izumi', '1c6c'), ('Makoto,Yuka', '1c74')):
    N[a.encode()] = bytes(r11.str_to_r11_bytes(es[b], 'es'))
N[b'??'] = bytes(r11.str_to_r11_bytes(es['1ba8'], 'es'))   # la v0.3 usa dos signos; el español, tres
AB = [r11.str_to_r11_bytes(c) for c in '「『（']
L = open(sys.argv[1], 'rb').read().split(b'\n'); n = 0
for i in range(4, len(L) - 1, 3):
    for ab in AB:
        k = L[i].find(ab)
        if 0 < k <= 24 and L[i][:k] in N: L[i+1] = N[L[i][:k]] + L[i][k:]; n += 1; break
open(sys.argv[2], 'wb').write(b'\n'.join(L))
if n: print(os.path.basename(sys.argv[1]), n, 'nombres')
