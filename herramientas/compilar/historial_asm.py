#!/usr/bin/env python3
"""Historial sin cortes: aplica a BOOT.BIN la seccion "RAISING THE LIMIT OF CHARACTERS DISPLAYED IN THE TEXT LOG"
de src/boot-patches-n7.asm (la ISO v0.3 no la trae y corta cada linea del historial a 48 letras).
Es un ensamblador minimo: solo conoce las instrucciones que usa esa seccion."""
import re, struct, os
BASE = 0x08803F60
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = {n: i for i, n in enumerate('zero at v0 v1 a0 a1 a2 a3 t0 t1 t2 t3 t4 t5 t6 t7 s0 s1 s2 s3 s4 s5 s6 s7 t8 t9 k0 k1 gp sp fp ra'.split())}
MEM = dict(lb=32, lh=33, lw=35, lbu=36, lhu=37, sb=40, sh=41, sw=43)
INM = dict(addiu=9, sltiu=11, andi=12, ori=13)
def num(s): return eval(s, {'__builtins__': {}})
def ins(t, pc, et):
    op, _, a = t.partition(' '); a = [x.strip() for x in a.replace('\t', ' ').split(',')] if a.strip() else []
    if op == 'nop': return 0
    if op == 'jr': return R[a[0]] << 21 | 8
    if op == 'mflo': return R[a[0]] << 11 | 0x12
    if op == 'mtlo': return R[a[0]] << 21 | 0x13
    if op == 'madd': return R[a[0]] << 21 | R[a[1]] << 16 | 0x1C
    if op == 'li': return 9 << 26 | R[a[0]] << 16 | num(a[1]) & 0xffff
    if op in INM: return INM[op] << 26 | R[a[1]] << 21 | R[a[0]] << 16 | num(a[2]) & 0xffff
    if op in MEM:
        m = re.fullmatch(r'(.+)\((\w+)\)', a[1]); return MEM[op] << 26 | R[m[2]] << 21 | R[a[0]] << 16 | num(m[1]) & 0xffff
    if op in ('beq', 'bne', 'b'):
        if op == 'b': a = ['zero', 'zero'] + a
        d = et[a[2]] if a[2] in et else num(a[2])
        return (5 if op == 'bne' else 4) << 26 | R[a[0]] << 21 | R[a[1]] << 16 | (d - pc - 4) >> 2 & 0xffff
    raise ValueError(t)
def leer():
    s = open(RAIZ + '/src/boot-patches-n7.asm', encoding='utf-8').read()
    s = s[s.index('//B-1)'):]
    i = s.index('@WHITESPACE_HACK:'); j = s.index('.endarea', i)      # otro arreglo que aqui no se usa: el hueco queda vacio
    s = s[:i] + 'nop\n' * 32 + s[j:]
    out = []
    for l in s.split('\n'):
        l = re.split(r'//|;', l)[0]
        out += [x.strip().replace('\t', ' ') for x in l.split('::') if x.strip()]
    return out
def ensamblar():
    """-> [(offset de archivo, bytes)]"""
    L = leer(); et = {}
    for paso in (0, 1):
        pos = None; out = []
        for t in L:
            if t.startswith('.orga'): pos = num(t[5:]); continue
            if t.startswith('.org'): pos = num(t[4:]) - BASE; continue
            if t.startswith('.skip'): pos += num(t[5:]); continue
            if t.startswith(('.area', '.endarea', '.close')): continue
            if t.endswith(':'): et[t[:-1]] = pos + BASE; continue
            if t.startswith('.fill'): x = bytes(num(t[5:]))
            elif t.startswith('.d32'): x = struct.pack('<I', num(t[4:]))
            elif t.startswith('.byte'): x = bytes(num('[' + t[5:] + ']'))
            else: x = struct.pack('<I', ins(re.sub(r'\s+', ' ', t), pos + BASE, et)) if paso else b'\0\0\0\0'
            out.append((pos, x)); pos += len(x)
    return out
def aplicar(b):
    u = lambda a: struct.unpack_from('<I', b, a - BASE)[0]
    # el programa tiene que ser el de la v0.3 sin este arreglo
    assert (u(0x0884CA30), u(0x0884CBF0), u(0x0884D89C)) == ESPERADO, 'BOOT.BIN distinto del esperado'
    for o, x in ensamblar(): b[o:o+len(x)] = x
ESPERADO = (0x27bdff60, 0x8fbf0094, 0x36101780)
if __name__ == '__main__':
    for o, x in ensamblar(): print(hex(o), x.hex())
