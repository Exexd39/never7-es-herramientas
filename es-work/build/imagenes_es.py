#!/usr/bin/env python3
"""Imagenes de los menus en español.

Los cambios son PNG normales en es-work/imagenes/<ARCHIVO>_<numero>.png, del mismo tamaño que el original.
  imagenes_es.py aplicar DIR_ETC DIR_SALIDA   mete los PNG en los .BIP/.T2P (lo llama build_es.sh)
  imagenes_es.py dias CHR.AFS DIR_SALIDA      lo mismo con las tarjetas de dia (CALEN)
  imagenes_es.py sacar DIR_ETC DIR_PNG        saca todas las imagenes a PNG
"""
import glob, os, re, struct, subprocess, sys, tempfile
import numpy as np
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
import gim
PNG = os.path.join(RAIZ, 'es-work/imagenes')
ARCH = ['TITLE', 'GAME', 'INFO', 'OPTION', 'TEXT', 'TIPS', 'ALBUM', 'MUSIC', 'HELP', 'TEX']
CARGANDO = (0x114380, 3388)      # imagen "Now loading." dentro de BOOT.BIN
EN_TEX = {1: 'INFO', 2: 'TEXT', 3: 'GAME', 4: 'OPTION', 5: 'TIPS'}   # copias dentro de TEX.BIP


def bip(prog, d):
    with tempfile.TemporaryDirectory() as t:
        a, b = t + '/a', t + '/b'
        open(a, 'wb').write(d)
        subprocess.run([f'{RAIZ}/bin/{prog}', a, b], check=True, capture_output=True)
        return open(b, 'rb').read()


def descomprimir(p): return bip('decompressbip', open(p, 'rb').read())
def comprimir(d): return bip('compressbip', d)


def leer(d):
    """imagen GIM o tarjeta de dia (sprite CALEN) -> RGBA"""
    return gim.read(d)[0] if d[:4] == b'MIG.' else sprite(d)


# --- tarjetas de dia: sprites de chr.afs, partidos en cuadros de 30x30 guardados de 32 en 32 ---
def sprite(d):
    e, pal, pix = (struct.unpack_from('<I', d, o)[0] for o in (4, 32, 36))
    n, _, _, _, w, h = struct.unpack_from('<6H', d, e); at = np.frombuffer(d[pix:], np.uint8); at = at[:len(at) // 512 * 512].reshape(-1, 512)
    o = np.zeros((h // 30 * 30 + 60, w // 30 * 30 + 60), np.uint8); uso = np.zeros(o.shape, bool)
    for g in range(n):
        _, t, gx, gy, c, r = struct.unpack_from('<2H4B', d, e + 12 + 8 * g)
        for i in range(c * r):
            v, u = (t + i) // 16 * 32 + 1, (t + i) % 16 * 32 + 1; y, x = (gy + i // c) * 30, (gx + i % c) * 30
            o[y:y + 30, x:x + 30] = at[v:v + 30, u:u + 30]; uso[y:y + 30, x:x + 30] = True
    a = np.frombuffer(d[pal:pal + 1024], np.uint8).reshape(256, 4)[o]; a[~uso] = 0
    return a[:h, :w].copy()


def sprite_nuevo(d, a):
    h, w = a.shape[:2]; c, r = -(-w // 30), -(-h // 30); assert c * r <= 32
    u, inv = np.unique(a.reshape(-1, 4), axis=0, return_inverse=True); inv = inv.ravel()
    p = np.zeros((256, 4), np.int32)
    if len(u) <= 256: p[:len(u)] = u
    else: p = gim.kmeans(u.astype(float), np.bincount(inv), 256); inv = gim.nearest(u, p)[inv]
    ix = np.pad(inv.reshape(h, w).astype(np.uint8), ((0, r * 30 - h), (0, c * 30 - w)), constant_values=int(p[:, 3].argmin())); ix = np.pad(ix, 1, mode='edge')
    at = np.zeros((64, 512), np.uint8)
    for i in range(c * r):
        y, x = i // c * 30, i % c * 30; at[i // 16 * 32:i // 16 * 32 + 32, i % 16 * 32:i % 16 * 32 + 32] = ix[y:y + 32, x:x + 32]
    e = 0x80; H = bytearray(0x100); struct.pack_into('<11I', H, 0, 10, e, *(e + 8 + 12 * k for k in range(1, 7)), 0x100, 0x1500, 0x9500)
    struct.pack_into('<6H2H4B', H, e, 1, 1, 0, 0, w, h, 2, 0, 0, 0, c, r)
    for k in range(4): struct.pack_into('<6H', H, e + 20 + 12 * k, 0, 1, 0, 0, w, h)
    H[e + 68:e + 78] = b'\0\0' + b'\xff' * 8
    s = bytes(H) + p.astype(np.uint8).tobytes() * 5 + at.tobytes()
    assert np.array_equal(sprite(s)[..., 3] > 0, a[..., 3] > 0) or len(u) > 256
    return s


def afs(p, patron):
    """saca de un .afs solo los archivos que hacen falta -> {nombre: datos}"""
    r = {}
    with open(p, 'rb') as f:
        n = struct.unpack('<4sI', f.read(8))[1]; T = struct.unpack(f'<{2 * n + 2}I', f.read(8 * n + 8)); o, t = T[-2:]
        if not o: f.seek(min(x for x in T[:-2:2] if x) - 8); o, t = struct.unpack('<2I', f.read(8))
        f.seek(o); N = f.read(t)
        for i in range(n):
            nom = N[48 * i:48 * i + 32].split(b'\0')[0].decode('ascii', 'replace')
            if re.fullmatch(patron, nom): f.seek(T[2 * i]); r[nom] = f.read(T[2 * i + 1])
    return r


def aplicar_dias(chr_afs, sal):
    """escribe en sal los CALEN*.BIP/.T2P cambiados"""
    C = {k: p for k in range(1, 8) if os.path.exists(p := f'{PNG}/CALEN_{k:03}.png')}
    if not C: return print('Tarjetas de dia: ninguna')
    O = afs(chr_afs, r'CALEN\d\.(BIP|T2P)'); os.makedirs(sal, exist_ok=True)
    for k, p in C.items():
        im = Image.open(p).convert('RGBA'); d = bip('decompressbip', O[f'CALEN{k}.BIP']); v = sprite(d); a = np.array(im)
        assert a.shape == v.shape, f'{p}: debe medir {v.shape[1]}x{v.shape[0]}'
        open(f'{sal}/CALEN{k}.BIP', 'wb').write(comprimir(sprite_nuevo(d, a)))
        m = bip('decompressbip', O[f'CALEN{k}.T2P']); g = gim.read(m)[0]
        open(f'{sal}/CALEN{k}.T2P', 'wb').write(comprimir(gim.write(m, np.array(im.resize((g.shape[1], g.shape[0]), Image.LANCZOS)))))
    print('Tarjetas de dia en español:', len(C))


def lista(etc, chr_afs='es-build/base/chr.afs', boot='es-build/base/BOOT.BIN'):
    """-> {ARCHIVO: [datos gim o None]}"""
    r = {}
    for a in ARCH:
        p = f'{etc}/{a}.BIP'
        if os.path.exists(p): r[a] = [x if x[:4] == b'MIG.' else None for x in gim.cnt_split(descomprimir(p))[1]]
    if os.path.exists(boot): r['BOOT'] = [open(boot, 'rb').read()[CARGANDO[0]:sum(CARGANDO)]]
    if os.path.exists(chr_afs):
        r['CALEN'] = [None] + [bip('decompressbip', d) for _, d in sorted(afs(chr_afs, r'CALEN\d\.BIP').items())]
    return r


def poner(d, p):
    nuevo, viejo = np.array(Image.open(p).convert('RGBA')), gim.read(d)[0]
    assert nuevo.shape == viejo.shape, f'{p}: debe medir {viejo.shape[1]}x{viejo.shape[0]}'
    return gim.write(d, nuevo)


def aplicar(etc, sal):
    cambios = {}
    for p in sorted(glob.glob(PNG + '/*.png')):
        m = re.fullmatch(r'([A-Z]+)_(\d+)\.png', os.path.basename(p))
        if m and m[1] in ('CALEN', 'BOOT'): continue      # van aparte
        if not m or m[1] not in ARCH: print('imagen ignorada:', p); continue
        cambios.setdefault(m[1], {})[int(m[2])] = p
    if not cambios: return print('Imagenes: ninguna')
    n = 0; hechos = {}; tex = cambios.pop('TEX', {})
    for a, c in cambios.items():
        partes = gim.cnt_split(descomprimir(f'{etc}/{a}.BIP'))[1]
        for i, p in c.items(): partes[i] = poner(partes[i], p); n += 1
        hechos[a] = comprimir(gim.cnt_join(partes)); open(f'{sal}/{a}.BIP', 'wb').write(hechos[a])
    if tex or any(a in hechos for a in EN_TEX.values()):
        partes = gim.cnt_split(descomprimir(f'{etc}/TEX.BIP'))[1]
        for i, a in EN_TEX.items():
            if a in hechos: partes[i] = hechos[a]
        for i, p in tex.items(): partes[i] = poner(partes[i], p); n += 1
        open(f'{sal}/TEX.BIP', 'wb').write(comprimir(gim.cnt_join(partes)))
    print('Imagenes en español:', n)


def sacar(etc, sal):
    os.makedirs(sal, exist_ok=True)
    for a, L in lista(etc).items():
        for i, d in enumerate(L):
            if d: Image.fromarray(leer(d), 'RGBA').save(f'{sal}/{a}_{i:03}.png')


if __name__ == '__main__':
    {'aplicar': aplicar, 'dias': aplicar_dias, 'sacar': sacar}[sys.argv[1]](*sys.argv[2:4])
