"""Leer y reescribir imagenes GIM de PSP (MIG.00.1PSP) y contenedores CNT de Never7.

Solo se cambia el contenido de los pixeles: cabeceras, tamanos y formato quedan iguales.
"""
import struct
import numpy as np

BPP = {0: 16, 1: 16, 2: 16, 3: 32, 4: 4, 5: 8}


def u(fmt, d, o):
    return struct.unpack_from("<" + fmt, d, o)


def cnt_split(d):
    """-> (cabecera, [trozos])"""
    n = u("I", d, 0)[0]
    offs = u("%dI" % n, d, 4)
    base = (4 + 4 * n + 15) // 16 * 16
    ends = list(offs[1:]) + [None]
    return base, [d[base + a * 16: (base + b * 16) if b is not None else len(d)] for a, b in zip(offs, ends)]


def cnt_join(parts):
    n = len(parts)
    head = 4 + 4 * n
    base = (head + 15) // 16 * 16
    offs, body, pos = [], b"", 0
    for p in parts:
        p = p + b"\0" * (-len(p) % 16)
        offs.append(pos // 16)
        body += p
        pos += len(p)
    h = struct.pack("<I%dI" % n, n, *offs)
    return h + b"\0" * (base - len(h)) + body


def blocks(d):
    """bloques de imagen (4) y paleta (5), en orden"""
    out = []

    def walk(o, end):
        while o + 16 <= end:
            t, _, size, nxt, data = u("HHIII", d, o)
            if size == 0 or nxt == 0:
                break
            if t in (2, 3):
                walk(o + nxt, min(o + size, end))
            elif t in (4, 5):
                out.append((t, o + data))
            o += size
    walk(16, len(d))
    return out


class Img:
    def __init__(s, d, o):
        (s.hsize, _, s.fmt, s.order, s.w, s.h, s.bpp, s.pa, s.ha) = u("HHHHHHHHH", d, o)
        s.o = o
        off = u("I", d, o + 28)[0]
        s.data = o + off
        s.stride = (s.w * s.bpp // 8 + s.pa - 1) // s.pa * s.pa
        s.rows = (s.h + s.ha - 1) // s.ha * s.ha
        s.n = s.stride * s.rows


def unswizzle(b, stride, rows):
    a = np.frombuffer(b, np.uint8).reshape(rows // 8, stride // 16, 8, 16)
    return a.transpose(0, 2, 1, 3).reshape(rows, stride)


def swizzle(a, stride, rows):
    return a.reshape(rows // 8, 8, stride // 16, 16).transpose(0, 2, 1, 3).tobytes()


def colors(b, fmt):
    if fmt == 3:
        return np.frombuffer(b, np.uint8).reshape(-1, 4).copy()
    v = np.frombuffer(b, "<u2").astype(np.uint32)
    if fmt == 0:
        c = [(v & 31) * 255 // 31, (v >> 5 & 63) * 255 // 63, (v >> 11 & 31) * 255 // 31, np.full_like(v, 255)]
    elif fmt == 1:
        c = [(v & 31) * 255 // 31, (v >> 5 & 31) * 255 // 31, (v >> 10 & 31) * 255 // 31, (v >> 15) * 255]
    else:
        c = [(v & 15) * 17, (v >> 4 & 15) * 17, (v >> 8 & 15) * 17, (v >> 12) * 17]
    return np.stack(c, 1).astype(np.uint8)


def pack_colors(c, fmt):
    if fmt == 3:
        return c.astype(np.uint8).tobytes()
    r, g, b, a = [c[:, i].astype(np.uint32) for i in range(4)]
    if fmt == 0:
        v = r >> 3 | (g >> 2) << 5 | (b >> 3) << 11
    elif fmt == 1:
        v = r >> 3 | (g >> 3) << 5 | (b >> 3) << 10 | (a >> 7) << 15
    else:
        v = r >> 4 | (g >> 4) << 4 | (b >> 4) << 8 | (a >> 4) << 12
    return v.astype("<u2").tobytes()


def _parts(d):
    im = pal = None
    for t, o in blocks(d):
        if t == 4 and im is None:
            im = Img(d, o)
        if t == 5 and pal is None:
            pal = Img(d, o)
    return im, pal


def read(d):
    """-> (rgba [h,w,4], indices o None, paleta o None)"""
    im, pal = _parts(d)
    raw = d[im.data: im.data + im.n]
    a = unswizzle(raw, im.stride, im.rows) if im.order else np.frombuffer(raw, np.uint8).reshape(im.rows, im.stride)
    if im.fmt in (4, 5):
        if im.fmt == 4:
            ix = np.stack([a & 15, a >> 4], 2).reshape(im.rows, -1)
        else:
            ix = a
        p = colors(d[pal.data: pal.data + pal.w * pal.bpp // 8], pal.fmt)
        full = np.zeros((256, 4), np.uint8)
        full[:len(p)] = p
        ix = ix[:im.h, :im.w]
        return full[ix], ix.copy(), p
    c = colors(a.tobytes(), im.fmt).reshape(im.rows, -1, 4)
    return c[:im.h, :im.w].copy(), None, None


def write(d, rgba, quant=True):
    """devuelve d con los pixeles cambiados. En imagenes con paleta calcula paleta nueva si hace falta."""
    d = bytearray(d)
    im, pal = _parts(bytes(d))
    old, ix0, p0 = read(bytes(d))
    ch = np.any(old != rgba, axis=2)
    if not ch.any():
        return bytes(d)
    if im.fmt in (4, 5):
        n = min(len(p0), 16 if im.fmt == 4 else 256)
        px = rgba.reshape(-1, 4)
        uniq, inv = np.unique(px, axis=0, return_inverse=True)
        inv = inv.ravel()
        p = p0[:n].astype(np.int32)
        if quant and len(uniq) <= n:
            p = np.zeros((n, 4), np.int32)
            p[:len(uniq)] = uniq
        elif quant:
            p = kmeans(uniq.astype(np.float64), np.bincount(inv), n)
        near = nearest(uniq, p)
        ix = near[inv].reshape(im.h, im.w).astype(np.uint8)
        if quant:
            d[pal.data: pal.data + n * pal.bpp // 8] = pack_colors(p, pal.fmt)
        full = np.zeros((im.rows, im.stride * 8 // im.bpp), np.uint8)
        full[:im.h, :im.w] = ix
        a = full if im.fmt == 5 else (full[:, 0::2] | full[:, 1::2] << 4).astype(np.uint8)
    else:
        full = np.zeros((im.rows, im.stride * 8 // im.bpp, 4), np.uint8)
        full[:im.h, :im.w] = rgba
        a = np.frombuffer(pack_colors(full.reshape(-1, 4), im.fmt), np.uint8).reshape(im.rows, im.stride)
    b = swizzle(a, im.stride, im.rows) if im.order else a.tobytes()
    d[im.data: im.data + im.n] = b
    return bytes(d)


def _pm(c):
    c = np.asarray(c, np.float64)
    a = c[:, 3:4] / 255
    return np.concatenate([c[:, :3] * a, c[:, 3:4] * 1.5], 1)


def nearest(cols, p):
    x, y = _pm(cols), _pm(p)
    out = np.empty(len(x), np.int64)
    for i in range(0, len(x), 4096):
        out[i:i + 4096] = ((x[i:i + 4096, None] - y[None]) ** 2).sum(2).argmin(1)
    return out


def kmeans(uniq, cnt, n, it=12):
    w = np.sqrt(cnt.astype(np.float64))
    x = _pm(uniq)
    rng = np.random.default_rng(7)
    cent = [int(np.argmax(w))]
    dist = ((x - x[cent[0]]) ** 2).sum(1)
    for _ in range(n - 1):
        k = int(np.argmax(dist * w))
        cent.append(k)
        dist = np.minimum(dist, ((x - x[k]) ** 2).sum(1))
    p = uniq[cent].copy()
    for _ in range(it):
        lab = nearest(uniq, p)
        for k in range(n):
            m = lab == k
            if m.any():
                ww = w[m] * (uniq[m, 3] / 255 + 1e-3)
                p[k, :3] = (uniq[m, :3] * ww[:, None]).sum(0) / ww.sum()
                p[k, 3] = np.average(uniq[m, 3], weights=w[m])
    return np.clip(np.round(p), 0, 255).astype(np.int32)
