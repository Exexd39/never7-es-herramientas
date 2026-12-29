#!/usr/bin/env python3
"""Genera los textos de menu en español a partir de es-work/*.txt.
  tips_es_1/2.txt  -> secciones ~es de text/tips-psp-n7.txt
  menu_es.txt      -> text/other-psp-n7-es/init.bin.utf8.txt
  sinopsis_es.txt  -> text/other-psp-n7-es/SHORTCUT.SCN.txt  (los titulos salen por regla)
  boot_es.txt      -> BOOT.BIN (con --boot entrada salida)
Uso (raiz del repo):  python3 es-work/build/textos_es.py [--boot BOOT.BIN BOOT_ES.BIN]"""
import sys, os, re, struct
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(RAIZ); sys.path.insert(0, 'py-src')
import r11
W = {int(m[1]): (int(m[2]), int(m[3])) for m in
     re.finditer(r'^\s*(\d+): (\d+):(\d+)', open('text/font/es-glyph-widths.txt').read(), re.M)}
TIPS_PX, TIPS_LIN, SIN_PX, SIN_LIN = 412, 10, 218, 5

def ancho(s):
    n = 0
    for c in s:
        if c == ' ': n += 4; continue
        l, r = W.get(r11.str_to_r11_font_codepoints(c, 'es')[0], (0, 15)); n += r - l + 3
    return n - 2
def cortar(t, px):
    out = []
    for par in re.split(r' / ?', t):
        cur = ''
        for w in par.split():
            if cur and ancho(cur + ' ' + w) > px: out.append(cur); cur = w
            else: cur = (cur + ' ' + w).strip()
        out.append(cur)
    return out
def fuente(p):
    return [l.rstrip('\n') for l in open(p, encoding='utf-8') if l.strip() and not l.startswith(';')]
def comprobar(s, donde):
    r11.str_to_r11_bytes(s, 'es', exception_on_unknown=True)

def tips():
    T = {}; cur = None
    for f in ('es-work/tips_es_1.txt', 'es-work/tips_es_2.txt'):
        for l in fuente(f):
            if l[0] == '@': i, tit = l[1:].split(' ', 1); cur = T[int(i)] = [tit, []]
            else: cur[1].append(l.split(' ', 1)[1])
    p = 'text/tips-psp-n7.txt'
    raw = open(p, 'rb').read(); crlf = b'\r\n' in raw; bom = raw[:3] == b'\xef\xbb\xbf'
    s = raw.decode('utf-8-sig').replace('\r\n', '\n')
    s = re.sub(r'~es\n.*?(?=\n~(?:cn|ru|tip)\b|\n+####)', '', s, flags=re.S)
    partes = re.split(r'(?m)^(?=~tip~\d+\n)', s); out = [partes[0]]; extra = 0
    for q in partes[1:]:
        i = int(re.match(r'~tip~(\d+)', q)[1]); tit, pgs = T.pop(i); pag = []
        for t in pgs:
            L = cortar(t, TIPS_PX)
            if len(L) > TIPS_LIN:  # se parte en dos paginas, mejor tras un punto
                k = (len(L) + 1)//2; cand = [j for j in range(3, len(L) - 2) if L[j-1][-1] in '.?!)”']
                if cand: k = min(cand, key=lambda j: abs(j - k))
                pag += [L[:k], L[k:]]; extra += 1
            else: pag.append(L)
        es = '~es\n' + tit + '\n' + ''.join(f'~es~{n}\n' + '\n'.join(L) + f'\n~es~{n}~\n' for n, L in enumerate(pag))
        comprobar(es, i)
        cuerpo, sep, resto = q.partition('####')
        out.append(cuerpo.rstrip('\n') + '\n\n' + es + '\n' + sep + resto)
    assert not T, T.keys()
    s = ''.join(out)
    if crlf: s = s.replace('\n', '\r\n')
    open(p, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + s.encode('utf-8'))
    print('tips ok; paginas partidas:', extra)

def init():
    ES = dict(l.split('|', 1) for l in fuente('es-work/menu_es.txt'))
    L = r11.readlines_utf8_crop_crlf('text/other-psp-n7-en/init.bin.utf8.txt'); out = []; i = 0
    while i < len(L):
        l = L[i]; out.append(l); i += 1
        m = re.match(r'^;([\da-fA-F]+);\d*;', l)
        if m and m[1] in ES:
            assert i < len(L) and L[i] and not L[i].startswith((';dupe', ';lit')), (l, L[i])
            comprobar(ES[m[1]], m[1]); out.append(ES.pop(m[1])); i += 1
    assert not ES, ES
    escribir('init.bin.utf8.txt', out)

DIA = {'Beginning': 'inicio', 'Afternoon': 'tarde', 'Evening': 'atardecer', 'Night': 'noche'}
def titulo(t):
    m = re.fullmatch(r'(?:(.+) - )?April (\d) \((1st|2nd)(\??)\)(?: \((\d)\)| (\w+))?', t)
    if m:
        s = (m[1] + ' - ' if m[1] else '') + f'{m[2]} de abril, vuelta {m[3][0]}{"(?)" if m[4] else ""}'
        return s + (f' ({m[5]})' if m[5] else '') + (f' ({DIA[m[6]]})' if m[6] else '')
    m = re.fullmatch(r'(.+) End(?: ([AB]))?', t); assert m, t
    return f'Final {m[2] + " " if m[2] else ""}de {m[1]}'
def atajos():
    sin = fuente('es-work/sinopsis_es.txt'); out = []; k = 0
    for l in r11.readlines_utf8_crop_crlf('text/other-psp-n7-en/SHORTCUT.SCN.txt'):
        if not l or l[0] in ';#': out.append(l); continue
        if '%n' in l:
            L = cortar(sin[k], SIN_PX); k += 1
            if len(L) > SIN_LIN: L = cortar(sin[k-1].replace(' / ', ' '), SIN_PX)
            if len(L) > SIN_LIN: print('SINOPSIS LARGA', k, len(L), '/'.join(L))
            l = '%n'.join(L)
        else: l = titulo(l)
        comprobar(l, l); out.append(l)
    assert k == len(sin)
    escribir('SHORTCUT.SCN.txt', out)
    ap = {'Yuka Cure': 'Yuka Cure', 'Okuhiko Cure': 'Okuhiko Cure', "Pinocchio's Tears": 'Las lágrimas de Pinocho'}
    out = []
    for l in r11.readlines_utf8_crop_crlf('text/other-psp-n7-en/APPEND.SCN.txt'):
        if l and l[0] not in ';#':
            for a, b in ap.items(): l = l.replace(a, b)
            l = l.replace('Scenario:', 'Guion:').replace('In cooperation with:', 'En colaboración con:'); comprobar(l, l)
        out.append(l)
    escribir('APPEND.SCN.txt', out)

def escribir(n, L):
    os.makedirs('text/other-psp-n7-es', exist_ok=True)
    open('text/other-psp-n7-es/' + n, 'w', encoding='utf-8-sig', newline='').write('\n'.join(L) + '\n')
    print(n, 'ok')

def comillas(b):
    """El programa solo separaba el nombre de quien habla si despues venia 「, 『 o （.
    Los textos en español usan “ y (, asi que el nombre salia pegado a la frase y sin su placa.
    Es el mismo cambio que trae src/boot-patches-n7.asm."""
    def I(op, rs, rt, v): return op << 26 | rs << 21 | rt << 16 | v & 0xffff
    Z, V0, V1, A0, S0, S1, S5 = 0, 2, 3, 4, 16, 17, 21
    def poner(ini, viejo, codigo):
        o = ini - 0x08803F60
        assert struct.unpack_from('<2I', b, o) == viejo, ('codigo inesperado', hex(ini))
        for i, c in enumerate(codigo):
            if c[0] in (4, 5): c = c[:3] + ((c[3] - (ini + 4*i + 4)) >> 2,)   # saltos beq / bne
            struct.pack_into('<I', b, o + 4*i, c[0] if len(c) == 1 else I(*c))
    si, no = 0x0881AEDC, 0x0881AB74
    poner(0x0881AEAC, (0x2402FF81, 0x7C041C20), [(9, Z, V0, 0x28), (4, A0, V0, si), (9, S1, S5, 1),
        (9, Z, V0, 0x81), (5, V0, A0, no), (9, Z, V0, 0x67), (36, S1, V1, 1), (4, V0, V1, si), (9, Z, V0, 0x75),
        (4, V0, V1, si), (9, Z, V0, 0x69), (5, V0, V1, no)])
    si, no = 0x0881B958, 0x0881B8F8
    poner(0x0881B924, (0, 0x02222021), [(9, Z, S0, 0x28), (0x02222021,), (32, A0, V1, 0), (4, S0, V1, si), (9, Z, V0, -0x7F),
        (5, V0, V1, no), (9, Z, V0, 0x67), (32, A0, V1, 1), (4, V0, V1, si), (9, Z, V0, 0x75), (4, V0, V1, si),
        (9, Z, V0, 0x69), (5, V0, V1, no)])
    o = 0x0881DCA4 - 0x08803F60                                         # nombre centrado en su placa (-10 -> -7)
    assert struct.unpack_from('<I', b, o)[0] == 0x2484FFF6; struct.pack_into('<I', b, o, 0x2484FFF9)

def boot(ent, sal):
    b = bytearray(open(ent, 'rb').read()); R = {}; n = 0
    L = r11.readlines_utf8_crop_crlf('text/other-psp-n7-en/BOOT.utf8.txt')
    for i, l in enumerate(L):
        m = re.match(r'^;([\da-fA-F]+);(\d+);(.*)$', l)
        if m: R[int(m[1], 16)] = (int(m[2]), m[3], L[i+1] if i+1 < len(L) else '')
    for l in fuente('es-work/boot_es.txt'):
        k, t = l.split('|', 1); o = int(k, 16); tam, jp, en = R.get(o, (11, '', ''))
        x = r11.str_to_r11_bytes(t, 'es', exception_on_unknown=True)
        assert len(x) <= tam, ('no cabe', k, len(x), tam)
        if jp and not en:  # sin traduccion inglesa: debe seguir ahi el japones original
            assert b[o:o+4] in (bytes(r11.str_to_r11_bytes(jp))[:4], b'Save', b'Play'), ('texto inesperado', k)
        assert b[o-1] == 0 and b[o+tam] == 0, ('limites', k)
        b[o:o+tam+1] = bytes(x).ljust(tam + 1, b'\0'); n += 1
    for o, tam, t in ((1194988, 18, 'Datos guardados'), (1195008, 59, 'Datos guardados de\nNever7 -the end of infinity-')):
        x = t.encode('utf-8'); assert len(x) <= tam
        b[o:o+tam+1] = x.ljust(tam + 1, b'\0')
    comillas(b); import historial_asm; historial_asm.aplicar(b)
    if os.path.exists('es-work/imagenes/BOOT_000.png'):      # "Now loading."
        import imagenes_es as im
        o, t = im.CARGANDO; b[o:o+t] = im.poner(bytes(b[o:o+t]), 'es-work/imagenes/BOOT_000.png')
    open(sal, 'wb').write(b); print('BOOT:', n, 'textos')

if __name__ == '__main__':
    if '--boot' in sys.argv: boot(*sys.argv[-2:])
    else: tips(); init(); atajos()
