# -*- coding: utf-8 -*-
"""
Validador de traduccion ES para text/chapters-psp-n7/*.txt.

Comprueba, archivo por archivo, que cada linea ES:
  1. existe (no queda 'ES PLACEHOLDER')
  2. conserva EXACTAMENTE las secuencias de control de la linea EN (la base real)
  3. conserva las marcas %TSxxx de TIPS
  4. no esta vacia
  5. no excede el limite de buffer del motor (480 chars por pagina)
  6. no usa caracteres que falten en la tabla de fuentes (si se le pasa --charset)
Ademas avisa si la linea ES es mucho mas larga que la EN (posible desbordamiento).

Uso:
  python validar_es.py                  # todos los archivos
  python validar_es.py OP.txt L1D1N_1.txt
  python validar_es.py --solo-pendientes
"""
import io, os, re, sys, collections

AQUI = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(AQUI, 'chapters-psp-n7')
CHARSET = os.path.join(AQUI, 'charset-tables', 'r11-es-font-table.txt')

CONTROL_RE = re.compile(r'%(?:TS[0-9]{3}|C[0-9A-Fa-f]{4}|[0-9]{3}|[A-Za-z])')

def is_control_only(line):
    cs = {"K","N","O","P","V","p","s","n","S","d","TE","FS","LL","LC","LR","FE","XS","XE","W"}
    while line.startswith('%') and not line.startswith('%TS'):
        seq = line[1:3]
        if not seq.strip(): return True
        if seq[0].isdigit():
            seq = line[1:4]
            if 'd' in seq: seq = seq[:seq.index('d')+1]
        elif seq in cs: pass
        elif seq == 'TS' or seq[0] == 'C': seq = line[1:6]
        elif seq[0] == 'T' or seq[0] == 'X': seq = line[1:5]
        elif seq[0] in cs: seq = seq[0]
        else: return False
        line = line[len(seq)+1:]
    return line.strip() == ''

def controls_of(line):
    return CONTROL_RE.findall(line)

def parse(path):
    """devuelve lista de dicts {jp,en,ru,es,num} alineados con el parser oficial"""
    txt = io.open(path, encoding='utf-8-sig').read()
    lines = txt.split('\n')
    if lines and lines[-1] == '': lines = lines[:-1]
    lines = [l for l in lines if not l.startswith('//')]

    blocks = []
    state = 'jp'; cur = None; num = 0
    for i, line in enumerate(lines):
        l = line.rstrip('\r')
        if state == 'jp':
            if l.strip() == '': continue
            num += 1
            cur = {'jp': l, 'num': num, 'line': i+1}
            state = 'en'
            if is_control_only(l):
                blocks.append(cur); cur = None; state = 'jp'
        elif state == 'en':
            cur['en'] = l; state = 'cn'
        elif state == 'cn':
            cur['cn'] = l; state = 'ru'
        elif state == 'ru':
            cur['ru'] = l; state = 'es'
        elif state == 'es':
            # formato de 4 lineas (sin ES): esta linea seria el siguiente JP o un blanco
            if l.strip() == '':
                cur.setdefault('es', None); blocks.append(cur); cur = None; state = 'jp'
            else:
                cur['es'] = l; state = 'after'
        elif state == 'after':
            if l.strip() != '':
                # no era ES tras blanco -> raro
                pass
            blocks.append(cur); cur = None; state = 'jp'
    if cur is not None:
        cur.setdefault('es', None); blocks.append(cur)
    return blocks

def load_charset():
    if not os.path.exists(CHARSET): return None
    chars = set()
    for line in io.open(CHARSET, encoding='utf-8-sig'):
        p = line.rstrip('\r\n').split('\t')
        if len(p) >= 3 and p[2]:
            chars.add(p[2])
    return chars

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    only_pending = '--solo-pendientes' in sys.argv
    charset = load_charset()

    files = args or sorted(f for f in os.listdir(DIR) if f.endswith('.txt'))

    totals = collections.Counter()
    problems = []

    for fn in files:
        path = os.path.join(DIR, fn)
        if not os.path.exists(path):
            print("no existe:", fn); continue
        blocks = parse(path)
        for b in blocks:
            totals['bloques'] += 1
            es = b.get('es')
            jp = b.get('jp', '')
            en = b.get('en', '')

            if es is None:
                totals['sin_es'] += 1
                if not only_pending:
                    problems.append((fn, b['line'], 'SIN LINEA ES', jp[:50]))
                continue
            if es.strip() == 'ES PLACEHOLDER':
                totals['pendiente'] += 1
                continue
            if es.strip() == '':
                totals['vacio'] += 1
                problems.append((fn, b['line'], 'ES VACIO', jp[:50]))
                continue

            totals['traducido'] += 1

            # 2/3: secuencias de control.
            # La linea EN es la base real: si EN no pone meta propia, el preproc
            # hereda la de JP, asi que ES debe repetir los codigos de EN (no los de JP).
            ce, cen = controls_of(en), controls_of(es)
            if ce != cen:
                totals['ctrl_mal'] += 1
                problems.append((fn, b['line'], f'CONTROLES EN={ce} ES={cen}', es[:70]))

            # 5: limite de buffer 480 por pagina (%P / %O resetean)
            # aproximamos: suma de longitudes entre resets
            page = 0; over = False
            for seg in re.split(r'%(?:P|O)', es):
                page = len(seg)
                if page > 480: over = True
            if over:
                totals['desborde'] += 1
                problems.append((fn, b['line'], 'BUFFER >480', es[:70]))

            # 6: caracteres no soportados
            if charset is not None:
                bad = sorted({c for c in es if c not in charset and c not in '\r\n\t%'})
                # los codigos de control entre %.. van aparte: ignorar lo que esta dentro de secuencias
                bad = [c for c in bad if not (c.isdigit() or c in 'ABCDEFabcdef')]
                if bad:
                    totals['chars_mal'] += 1
                    problems.append((fn, b['line'], 'CHARS SIN GLIFO: ' + ''.join(bad), es[:70]))

            # aviso: ES mucho mas larga que EN
            if en and len(es) > len(en) * 1.6 and len(es) > 90:
                totals['larga_aviso'] += 1
                problems.append((fn, b['line'], f'ES {len(es)} vs EN {len(en)} (posible desborde)', es[:70]))

    print("=== TOTALES ===")
    for k in ['bloques','traducido','pendiente','sin_es','vacio','ctrl_mal','desborde','chars_mal','larga_aviso']:
        if totals[k]:
            print(f"  {k}: {totals[k]}")
    print()
    if problems:
        print(f"=== PROBLEMAS ({len(problems)}) ===")
        for fn, ln, kind, sample in problems[:60]:
            print(f"  {fn}:{ln}  {kind}")
            print(f"      {sample}")
    else:
        print("Sin problemas.")

if __name__ == '__main__':
    main()
