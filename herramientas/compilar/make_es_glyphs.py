#!/usr/bin/env python3
"""Genera glifos españoles (á é í ó ú ñ ü ¿ ¡ y mayúsculas) en los huecos cirílicos 564..579
de la fuente FONT00 (ya en inglés), a partir de las letras latinas existentes.
Uso: make_es_glyphs.py <dir_glyphs>  (modifica PNG y glyph_data.txt en el sitio)"""
import sys, os, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'py-src'))
here = os.path.dirname(os.path.abspath(__file__))
import lib.png as png

D = sys.argv[1]
SLOT = 564
# (char, base glyph index, accent kind, uppercase?)
A, a = 784, 816
SPEC = [
  ('á', a+0, 'acute', False), ('é', a+4, 'acute', False), ('í', a+8, 'acute_i', False),
  ('ó', a+14, 'acute', False), ('ú', a+20, 'acute', False), ('ñ', a+13, 'tilde', False),
  ('ü', a+20, 'diaer', False), ('¿', 782, 'flip', False), ('¡', 752, 'flip', False),
  ('Á', A+0, 'acute', True), ('É', A+4, 'acute', True), ('Í', A+8, 'acute', True),
  ('Ó', A+14, 'acute', True), ('Ú', A+20, 'acute', True), ('Ñ', A+13, 'tilde', True),
  ('Ü', A+20, 'diaer', True),
]
CHARS = [s[0] for s in SPEC]

def load(i):
  w, h, rows, _ = png.Reader(filename=f'{D}/{i}.png').read()
  return [list(r) for r in rows]
def save(i, g):
  with open(f'{D}/{i}.png', 'wb') as f:
    png.Writer(16, 16, greyscale=True, bitdepth=2).write(f, g)

meta_path = f'{D}/glyph_data.txt'
lines = open(meta_path).read().split('\n')
def meta(i):
  m = re.match(r'\s*(\d+): (\d+):(\d+)', lines[4+i]); return int(m[2]), int(m[3])
def set_meta(i, l, r):
  lines[4+i] = '{0:5d}: {1:d}:{2:d}'.format(i, l, r)

def squish(g):
  # mayúsculas: filas 1..13 (13 filas) -> filas 3..13 (11 filas), dejando sitio al acento
  src = g[1:14]; out = [[0]*16 for _ in range(16)]
  for k in range(11):
    a0 = round(k*13/11); a1 = max(a0+1, round((k+1)*13/11))
    for c in range(16):
      out[3+k][c] = max(src[j][c] for j in range(a0, min(a1,13)))
  return out

# glifos nuevos del repo (comillas “ ” ‘ ’, ö, à, ä...), que la ISO v0.3 aún no trae
EN = os.path.join(here, '..', '..', 'text', 'font', 'glyphs-en')
en_meta = {int(m[1]): (int(m[2]), int(m[3])) for m in
           re.finditer(r'^\s*(\d+): (\d+):(\d+)', open(f'{EN}/glyph_data.txt').read(), re.M)}
for f in os.listdir(EN):
  if f.endswith('.png'):
    i = int(f[:-4])
    save(i, [list(r) for r in png.Reader(filename=f'{EN}/{f}').read()[2]]); set_meta(i, *en_meta[i])

for n, (ch, base, kind, upper) in enumerate(SPEC):
  g = load(base); l, r = meta(base); idx = SLOT + n
  if kind == 'flip':
    # giro de 180 grados dentro del ancho de la letra (la panza de ¿ queda a la izquierda)
    g = [[0]*l + row[l:r+1][::-1] + [0]*(15-r) for row in g[::-1]]
    # bajar 1 fila (que quede un poco bajo la línea, como en ¿ ¡ reales)
    g = [[0]*16] + g[:-1]
  else:
    if upper: g = squish(g)
    if kind == 'acute_i':
      for y in range(0, 4): g[y] = [0]*16
    cx = (l + r + 1) // 2
    t = 0 if upper else 1  # fila superior del acento
    if kind in ('acute', 'acute_i'):
      g[t+1][cx-1] = 3; g[t+1][cx] = 1; g[t][cx] = 3; g[t][cx+1] = 2
      if kind == 'acute_i' or ch == 'Í': r = max(r, cx+1); l = min(l, cx-1)
    elif kind == 'tilde':
      x0 = max(0, cx-3)
      pat1 = [0,3,3,1,0,0,3]; pat2 = [3,0,0,1,3,3,0]
      for k in range(7):
        if x0+k < 16:
          if pat1[k]: g[t][x0+k] = pat1[k]
          if pat2[k]: g[t+1][x0+k] = pat2[k]
      r = max(r, x0+6); l = min(l, x0)
    elif kind == 'diaer':
      for x in (cx-2, cx+1): g[1 if upper else 2][x] = 3
  save(idx, g); set_meta(idx, l, r)
open(meta_path, 'w').write('\n'.join(lines))

# tabla de caracteres ES: clon de la EN con los huecos cirílicos reasignados
src = os.path.join(here, '..', '..', 'text', 'charset-tables', 'r11-en-font-table.txt')
out = os.path.join(here, '..', '..', 'text', 'charset-tables', 'r11-es-font-table.txt')
tl = open(src, encoding='utf-8-sig').read().split('\n')
# la tabla EN ya reutiliza algunos huecos (p. ej. é en ⑬, ü en ⑫) con glifos que la ISO v0.3
# no tiene: se devuelven a su carácter original para que ganen nuestros huecos 564-579
for i, row in enumerate(tl):
  parts = row.split('\t')
  if len(parts) > 2 and parts[2] in CHARS and not (SLOT <= i < SLOT + len(CHARS)):
    orig = parts[3].lstrip('# ').strip() if len(parts) > 3 and parts[3].startswith('#') else ''
    parts[2] = orig[:1] if orig else chr(0xE000 + i)
    tl[i] = '\t'.join(parts)
for n, ch in enumerate(CHARS):
  i = SLOT + n
  parts = tl[i].split('\t'); assert parts[0] == f'{i}:'
  parts[2] = ch; tl[i] = '\t'.join(parts)
open(out, 'w', encoding='utf-8-sig', newline='').write('\n'.join(tl))
print('ok', len(SPEC), 'glifos')
