#!/usr/bin/env python3
"""Reempaqueta un AFS reemplazando los archivos que existan en <dir> (por nombre).
Uso: afs_replace.py in.afs out.afs dir/"""
import sys, os, struct
src, dst, d = sys.argv[1:4]
b = open(src, 'rb').read()
assert b[:4] == b'AFS\0'
n, = struct.unpack_from('<I', b, 4)
ents = [struct.unpack_from('<II', b, 8 + 8*i) for i in range(n + 1)]
ntoff, ntsize = ents[n]
ntptr = 8 + 8*n
first0 = min(o for o, s_ in ents[:n] if o)
if (ntoff, ntsize) == (0, 0):
    ntptr = first0 - 8
    ntoff, ntsize = struct.unpack_from('<II', b, ntptr)
names = []
for i in range(n):
    rec = b[ntoff + 48*i: ntoff + 48*i + 48]
    names.append((rec[:32].split(b'\0')[0].decode('ascii', 'replace'), rec))
AL = 0x800
al = lambda x: (x + AL - 1) // AL * AL
first = min(o for o, s in ents[:n] if o)
out = bytearray(b[:first])
newrecs = []; replaced = 0
for i in range(n):
    o, s = ents[i]; name, rec = names[i]
    if (o, s) == (0, 0):
        newrecs.append(rec); continue
    p = os.path.join(d, name)
    if name and os.path.isfile(p):
        data = open(p, 'rb').read(); replaced += 1
    else:
        data = b[o:o+s]
    pos = len(out)
    struct.pack_into('<II', out, 8 + 8*i, pos, len(data))
    out += data; out += b'\0' * (al(len(out)) - len(out))
    rec = bytearray(rec); struct.pack_into('<I', rec, 44, len(data)); newrecs.append(bytes(rec))
pos = len(out); nt = b''.join(newrecs)
struct.pack_into('<II', out, ntptr, pos, len(nt))
out += nt; out += b'\0' * (al(len(out)) - len(out))
open(dst, 'wb').write(out)
print(f'{os.path.basename(dst)}: {replaced} archivos reemplazados, {len(b)} -> {len(out)} bytes')
