#!/usr/bin/env python3
"""Reemplaza archivos dentro de una ISO ISO9660 (PSP) en el sitio.
Si el archivo nuevo cabe en el hueco del original, se escribe ahí; si no, se añade al final
de la ISO y se actualiza el registro de directorio.
Uso: iso_patch.py juego.iso /PSP_GAME/USRDIR/mac.afs mac.afs [/RUTA/otro archivo ...]
     iso_patch.py --extract juego.iso carpeta /PSP_GAME/USRDIR/mac.afs ..."""
import sys, struct
S = 2048

def walk(f, lba, size, path=''):
    f.seek(lba*S); data = f.read(size); i = 0
    while i < len(data):
        l = data[i]
        if l == 0:
            i = (i//S + 1)*S; continue
        rec = data[i:i+l]
        ext, = struct.unpack('<I', rec[2:6]); ln, = struct.unpack('<I', rec[10:14]); fl = rec[25]
        name = rec[33:33+rec[32]]
        if name not in (b'\x00', b'\x01'):
            p = path + '/' + name.decode('ascii', 'replace').split(';')[0]
            yield p, ext, ln, fl, lba*S + i
            if fl & 2: yield from walk(f, ext, ln, p)
        i += l

def extract(iso, outdir, paths):
    f = open(iso, 'rb'); f.seek(16*S); pvd = f.read(S); root = pvd[156:190]
    for p, ext, ln, fl, _ in walk(f, struct.unpack('<I', root[2:6])[0], struct.unpack('<I', root[10:14])[0]):
        if p in paths:
            f.seek(ext*S); open(outdir + '/' + p.split('/')[-1], 'wb').write(f.read(ln))

def main():
    if sys.argv[1] == '--extract':
        return extract(sys.argv[2], sys.argv[3], sys.argv[4:])
    iso = sys.argv[1]; pairs = list(zip(sys.argv[2::2], sys.argv[3::2]))
    f = open(iso, 'r+b')
    f.seek(16*S); pvd = bytearray(f.read(S)); assert pvd[1:6] == b'CD001'
    root = pvd[156:190]
    ents = list(walk(f, struct.unpack('<I', root[2:6])[0], struct.unpack('<I', root[10:14])[0]))
    starts = sorted(set(e[1] for e in ents if e[2] > 0))
    for isopath, local in pairs:
        e = [x for x in ents if x[0] == isopath]; assert e, 'no existe ' + isopath
        p, ext, ln, fl, recoff = e[0]
        data = open(local, 'rb').read()
        nxt = min([s for s in starts if s > ext] or [ext + (ln + S - 1)//S])
        room = (nxt - ext) * S
        if len(data) <= room:
            newext = ext; where = 'en el sitio'
        else:
            f.seek(0, 2); end = f.tell(); newext = (end + S - 1)//S; where = 'al final'
        f.seek(newext*S); f.write(data)
        pad = (-len(data)) % S
        if pad: f.write(b'\0'*pad)
        # registro de directorio: extent (LE+BE) y tamaño (LE+BE)
        f.seek(recoff + 2); f.write(struct.pack('<I', newext) + struct.pack('>I', newext))
        f.write(struct.pack('<I', len(data)) + struct.pack('>I', len(data)))
        print(f'{isopath}: {ln} -> {len(data)} bytes ({where})')
    f.seek(0, 2); total = (f.tell() + S - 1)//S
    struct.pack_into('<I', pvd, 80, total); struct.pack_into('>I', pvd, 84, total)
    f.seek(16*S); f.write(pvd); f.close()

if __name__ == '__main__':
    main()
