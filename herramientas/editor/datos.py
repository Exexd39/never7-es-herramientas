"""Textos de Never7 ES: leer, revisar, guardar y deshacer.

Usa las mismas funciones que la compilacion (corte de linea, letra, nombres), asi que lo que
muestra la vista previa es lo que se vera en el juego. Los archivos fuente son los de siempre:
  text/chapters-psp-n7/*.txt, es-work/tips_es_*.txt, menu_es.txt, sinopsis_es.txt, boot_es.txt
"""
import hashlib, glob, io, json, os, re, sys, threading, time
from contextlib import redirect_stderr

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(RAIZ)
for d in ('es-work/build', 'herramientas/revisar', 'py-src'):
    sys.path.insert(0, os.path.join(RAIZ, d))
import r11, r11.names as nombres, r11.tipsparser as tipsparser   # noqa: E402
import translation_preproc as pre, revisar as rev, textos_es as menus   # noqa: E402

ESTADO = 'es-build/editor'
HISTORIAL = ESTADO + '/historial.jsonl'
ARREGLOS = 'herramientas/revisar/arreglos_9_editor.txt'
LINEAS, CAR_PANTALLA = 4, 480
candado = threading.RLock()


def glifo_ok(c):
    return c == ' ' or c != '%' and c in r11._init_r11_charset('es')[1]


def raros(s):
    limpio = ''.join(t for t, es_codigo in trozos(s) if not es_codigo)
    return sorted({c for c in limpio if not glifo_ok(c)})


CODIGO = re.compile(r'%%?(?:TS\d{3}|T\d{3}|C[0-9A-Fa-f]{4}|XS\d\d|XE|X\w{3}|\d+d|TE|FS|LL|LC|LR|FE|[KNOPVpsnSdW])')


def trozos(s):
    """separa texto y codigos de control (%K, %N, %TS003, %CFFFF...) -> (trozo, es_codigo)"""
    i = 0
    for m in CODIGO.finditer(s):
        if m.start() > i: yield s[i:m.start()], False
        yield m[0], True
        i = m.end()
    if i < len(s): yield s[i:], False


def letras(m):
    if m == ['%']: return 'Hay un % suelto: para un porcentaje usa ％'
    return 'El juego no tiene estas letras: ' + ' '.join(m)


def escribir(p, datos):
    tmp = p + '.tmp'
    with open(tmp, 'wb') as f: f.write(datos)
    os.replace(tmp, p)


class Conflicto(Exception): pass


# ---------------------------------------------------------------- capitulos
class Capitulo:
    grupo = 'capitulos'

    def __init__(s, cap):
        s.id, s.cap = 'cap:' + cap, cap
        s.ruta = f'text/chapters-psp-n7/{cap}.txt'
        s.titulo = cap; s.mt = None

    def cargar(s):
        mt = os.stat(s.ruta).st_mtime_ns
        if mt == s.mt: return s
        s.bom, s.crlf, s.t, s.bl = rev.leer(s.ruta)
        s.filas = []
        for b, i in enumerate(s.bl):
            jp = s.t[i[0]]
            limpio = r11.rm_leading_control_sequence(r11.rm_trailing_control_sequence(r11.clean_translation_enc_issues(jp))[0])[0]
            quien = nombres.detectJpSpeakerAndBrackets(limpio, 'es')[3]
            s.filas.append(dict(k=str(b), jp=jp, en=s.t[i[1]] if len(i) > 1 else '',
                                es=s.t[i[4]] if len(i) > 4 else '', quien=quien, fija=len(i) < 5))
        s.mt, s._pag = mt, None
        return s

    def render(s, cambio=None):
        """lineas como salen de la compilacion; cambio = (bloque, texto) para la vista previa"""
        bk = []
        for b, f in enumerate(s.filas):
            x = pre.TlBucket(); x.jp, x.en, x.es = f['jp'], f['en'], f['es']
            if cambio and cambio[0] == b: x.es = cambio[1]
            if x.es: x.es = ''.join(c if e or all(map(glifo_ok, c)) else ''.join(q if glifo_ok(q) else '?' for q in c) for c, e in trozos(x.es))
            bk.append(x)
        with redirect_stderr(io.StringIO()):
            return [r11.r11_bytes_to_str(l, 'es').rstrip('\n') for l in pre.prepareTlLines(bk, 'es', 'n7', s.cap)]

    def paginas(s, cambio=None):
        """-> [ [ [(bloque, texto), ...] por linea ] por pantalla ]"""
        if cambio is None and s._pag is not None: return s._pag
        out, pag = [], [[]]
        def cerrar():
            nonlocal pag
            if any(x for l in pag for _, x in l): out.append(pag)
            pag = [[]]
        for b, l in enumerate(s.render(cambio)):
            q = s.filas[b]['quien']
            if q and l.startswith(q): l = l[len(q):]
            tr = list(trozos(l))
            if not any(e for _, e in tr):      # opcion o titulo: va suelto
                cerrar(); out.append([[(b, l)]]); continue
            for x, e in tr:
                if e and x in ('%P', '%O'): cerrar()
                elif e and x == '%N': pag.append([])
                elif not e: pag[-1].append((b, x))
        cerrar()
        if cambio is None: s._pag = out
        return out

    def _en_largas(s):
        """bloques donde la version inglesa usa pantalla completa (mas de 4 lineas)"""
        if getattr(s, '_enl', None) is not None: return s._enl
        s._enl = set(); p = f'text/tmp-n7/mac-psp-jp/{s.cap}.txt'
        if os.path.exists(p):
            L = open(p, 'rb').read().split(b'\n')[3:]; pg, n = [], 1
            for b in range(len(L) // 3):
                try: x = r11.r11_bytes_to_str(L[b * 3 + 1], 'en')
                except Exception: continue
                pg.append(b)
                for cod in re.findall(r'%[NPO]', x):
                    if cod == '%N': n += 1
                    else:
                        if n > LINEAS: s._enl.update(range(pg[0] - 12, b + 13))
                        pg, n = [], 1
        return s._enl

    def problemas(s, cambio=None):
        r = {}
        def pon(b, nivel, msg): r.setdefault(b, []).append((nivel, msg))
        for b, f in enumerate(s.filas):
            es = cambio[1] if cambio and cambio[0] == b else f['es']
            if f['fija']: continue
            if not es.strip(): pon(b, 'error', 'Falta la traducción'); continue
            m = raros(es)
            if m: pon(b, 'error', letras(m))
            c, ce, cj = (rev.CODE.findall(x) for x in (es, f['en'], f['jp']))
            if c != ce and c != cj: pon(b, 'aviso', 'Los códigos % no coinciden con el original')
            for a, z in ('¿?', '¡!'):
                if es.count(a) > es.count(z): pon(b, 'aviso', f'Falta cerrar {a}')
            n = s.sugerencia(b, es)
            if n != es: pon(b, 'mejora', n)
        largas = s._en_largas()
        for pg in s.paginas(cambio):
            bs = [b for l in pg for b, _ in l]
            if not bs: continue
            while len(pg) > 1 and not pg[-1]: pg = pg[:-1]
            if len(pg) > LINEAS and bs[-1] not in largas:
                pon(bs[-1], 'aviso', f'No cabe en el cuadro: {len(pg)} líneas (máximo {LINEAS})')
            car = sum(len(x) for l in pg for _, x in l)
            if car > CAR_PANTALLA: pon(bs[-1], 'error', f'Pantalla demasiado larga: {car} letras (máximo {CAR_PANTALLA})')
        return r

    def sugerencia(s, b, es):
        f = s.filas[b]
        n = rev.comillas(rev.norm(rev.terminos(es, f['en']), f['en']), f['jp'])
        return n if rev.CODE.findall(n) == rev.CODE.findall(es) else es

    def vista(s, k, es):
        b = int(k); pgs = [p for p in s.paginas((b, es)) if any(x == b for l in p for x, _ in l)]
        return dict(tipo='dialogo', max=LINEAS, quien=s.filas[b]['quien'],
                    paginas=[[[[t, x == b] for x, t in l] for l in p] for p in pgs[:4]])

    def poner(s, ch):
        """ch = {bloque: texto}; una sola escritura por capitulo"""
        for k, es in ch.items(): s.t[s.bl[int(k)][4]] = s.filas[int(k)]['es'] = es
        escribir(s.ruta, (b'\xef\xbb\xbf' if s.bom else b'') + ('\r\n' if s.crlf else '\n').join(s.t).encode('utf-8'))
        q = f'es-work/applied/es_{s.cap}.py'
        if os.path.exists(q): rev.sincroniza(q, {int(k): es for k, es in ch.items()})
        s._pag = None; s.mt = os.stat(s.ruta).st_mtime_ns


# ---------------------------------------------------------------- archivos de una linea por texto
class Lista:
    grupo = 'menus'
    px, maxl, tipo = 420, None, 'linea'

    def __init__(s): s.mt = None

    def firma(s): return tuple(os.stat(p).st_mtime_ns for p in s.rutas)

    def cargar(s):
        f = s.firma()
        if f == s.mt: return s
        s.arch = {p: open(p, encoding='utf-8').read().split('\n') for p in s.rutas}
        s.filas, s.donde = [], {}
        for p, L in s.arch.items():
            for n, l in enumerate(L):
                if l.strip() and l[0] != ';':
                    x = s.leer(l)
                    if x: k, es = x; s.donde[k] = (p, n); s.filas.append(dict(k=k, es=es, jp='', en='', quien='', fija=False))
        s.referencias({x['k']: x for x in s.filas})
        s.mt = f
        return s

    def linea(s, k, es): return f'{k}|{es}'
    def leer(s, l): return l.split('|', 1)
    def cortado(s, es): return menus.cortar(es, s.px)

    def revisar(s, f, es):
        r = []
        if not es.strip() and f['en'].strip(): r.append(('error', 'Falta la traducción'))
        m = raros(es)
        if m: return r + [('error', letras(m))]
        if f.get('max'):
            n = len(r11.str_to_r11_bytes(es, 'es'))
            if n > f['max']: r.append(('error', f'No cabe: ocupa {n} de {f["max"]} bytes (una letra con tilde ocupa 2)'))
        if s.maxl and len(s.cortado(es)) > s.maxl: r.append(('aviso', f'Son {len(s.cortado(es))} líneas (máximo {s.maxl})'))
        return r

    def problemas(s, cambio=None):
        r = {}
        for i, f in enumerate(s.filas):
            x = s.revisar(f, cambio[1] if cambio and cambio[0] == f['k'] else f['es'])
            if x: r[i] = x
        return r

    def vista(s, k, es):
        f = next(x for x in s.filas if x['k'] == k)
        seguro = ''.join(c if glifo_ok(c) else '?' for c in es)
        d = dict(tipo=s.tipo, max=s.maxl, quien='', paginas=[[[[l, True]] for l in s.cortado(seguro)]])
        if f.get('max'): d['bytes'] = [len(r11.str_to_r11_bytes(seguro, 'es')), f['max']]
        return d

    def poner(s, ch):
        for k, es in ch.items():
            p, n = s.donde[k]; s.arch[p][n] = s.linea(k, es)
            next(x for x in s.filas if x['k'] == k)['es'] = es
        for p in {s.donde[k][0] for k in ch}: escribir(p, '\n'.join(s.arch[p]).encode('utf-8'))
        s.mt = s.firma()


def ref_tabla(p):
    """archivos ';offset;tamano;japones' + linea en ingles"""
    L = r11.readlines_utf8_crop_crlf(p); R = {}
    for i, l in enumerate(L):
        m = re.match(r'^;([\da-fA-F]+);(\d*);(.*)$', l)
        if m: R[m[1].lower()] = (int(m[2] or 0), m[3], L[i + 1] if i + 1 < len(L) and not L[i + 1].startswith(';') else '')
    return R


class Menu(Lista):
    id, titulo, rutas = 'menu', 'Nombres, rutas y capítulos', ['es-work/menu_es.txt']
    def referencias(s, F):
        R = ref_tabla('text/other-psp-n7-en/init.bin.utf8.txt')
        for k, f in F.items(): _, f['jp'], f['en'] = R.get(k.lower(), (0, '', ''))
    def cortado(s, es): return [es]


class Sistema(Lista):
    id, titulo, rutas = 'sistema', 'Mensajes del sistema', ['es-work/boot_es.txt']
    def referencias(s, F):
        R = ref_tabla('text/other-psp-n7-en/BOOT.utf8.txt')
        for k, f in F.items(): f['max'], f['jp'], f['en'] = R.get(k.lower(), (11, '', ''))
    def cortado(s, es): return re.split(r'%[Nn]|\\n', es)
    def revisar(s, f, es):
        r = Lista.revisar(s, f, es)
        dat = lambda t: re.findall(r'%(?:s|0?\d*d)', t)
        if f['en'] and dat(es) != dat(f['en']): r.append(('error', 'Los datos que rellena el juego (%s, %d) deben ser los mismos y en el mismo orden'))
        elif f['en'] and len(re.findall('%[SX]', es)) != len(re.findall('%[SX]', f['en'])): r.append(('aviso', 'Los códigos % no coinciden con el inglés'))
        return r


class Resumenes(Lista):
    id, titulo, rutas, px, maxl, tipo = 'resumenes', 'Resúmenes de escena', ['es-work/sinopsis_es.txt'], menus.SIN_PX, menus.SIN_LIN, 'resumen'
    def cargar(s): s.n = 0; return Lista.cargar(s)
    def leer(s, l): s.n += 1; return str(s.n), l
    def linea(s, k, es): return es
    def referencias(s, F):
        L = r11.readlines_utf8_crop_crlf('text/other-psp-n7-en/SHORTCUT.SCN.txt'); n = 0
        for i, l in enumerate(L):
            if l and l[0] not in ';#' and '%n' in l:
                n += 1; F[str(n)]['en'] = l.replace('%n', ' '); F[str(n)]['jp'] = L[i - 1].split(';')[-1].replace('%n', '')


class Glosario(Lista):
    id, titulo, rutas = 'glosario', 'Glosario (TIPS)', ['es-work/tips_es_1.txt', 'es-work/tips_es_2.txt']
    px, maxl, tipo, grupo = menus.TIPS_PX, menus.TIPS_LIN, 'glosario', 'menus'
    def leer(s, l):
        a, es = l.split(' ', 1)
        if a[0] == '@': s.cur = a; return a, es
        return s.cur + a, es
    def linea(s, k, es): return (k if '#' not in k else k[k.index('#'):]) + ' ' + es
    def referencias(s, F):
        for x in tipsparser.parse_tip_file('text/tips-psp-n7.txt'):
            i = f'@{int(x.id)}'
            for g in ('jp', 'en'):
                if i in F: F[i][g] = getattr(x.title, g) or ''
                for n, p in enumerate(getattr(x.pages, g) or []):
                    if f'{i}#{n}' in F: F[f'{i}#{n}'][g] = p.replace('%N', ' ')
    def revisar(s, f, es):      # mas de 10 lineas se parte solo en dos paginas
        return [x for x in Lista.revisar(s, f, es) if 'líneas' not in x[1] or len(s.cortado(es)) > 2 * s.maxl]


# ---------------------------------------------------------------- todo junto
nombres.init('n7')
DOCS, RES = {}, {}
for d in [Menu(), Sistema(), Resumenes(), Glosario()] + \
        [Capitulo(os.path.basename(p)[:-4]) for p in sorted(glob.glob('text/chapters-psp-n7/*.txt'))]:
    DOCS[d.id] = d


def doc(i):
    with candado: return DOCS[i].cargar()


def resumen(i):
    """para la lista de la izquierda: cuantos textos, cuantos faltan, cuantos avisos"""
    d = doc(i)
    if i in RES and RES[i]['mt'] == str(d.mt): return RES[i]
    P = d.problemas(); niv = [n for v in P.values() for n, _ in v]
    RES[i] = dict(id=i, titulo=d.titulo, grupo=d.grupo, n=len(d.filas), mt=str(d.mt),
                faltan=sum(1 for f in d.filas if not f['fija'] and not f['es'].strip() and f['en'].strip()),
                errores=niv.count('error'), avisos=niv.count('aviso'), mejoras=niv.count('mejora'))
    return RES[i]


def abrir(i):
    d = doc(i); P = d.problemas()
    return dict(id=i, titulo=d.titulo, grupo=d.grupo, filas=[dict(f, problemas=P.get(n, [])) for n, f in enumerate(d.filas)])


def fila(d, k): return next(f for f in d.filas if f['k'] == k)


def vista(i, k, es):
    with candado:
        d = doc(i); es = es.replace('\r', '').replace('\n', ' ')
        r = d.vista(k, es)
        n = next(n for n, f in enumerate(d.filas) if f['k'] == k)
        r['problemas'] = d.problemas((n if d.grupo == 'capitulos' else k, es)).get(n, [])
        return r


def _arreglos(ch):
    """ch = {(capitulo, bloque): texto o None}. revisar.py lee arreglos_*.txt en orden: este va el
    ultimo, asi no pisa lo editado a mano. Devuelve lo que habia antes."""
    L = open(ARREGLOS, encoding='utf-8').read().split('\n') if os.path.exists(ARREGLOS) else \
        ['# Cambios hechos con el editor (herramientas/editor). Mandan sobre los demas arreglos.']
    T = {}
    for l in L:
        m = re.match(r'(\w+):(\d+)\|(.*)$', l)
        if m: T[(m[1], m[2])] = m[3]
    antes = {c: T.get(c) for c in ch}
    for c, es in ch.items():
        T.pop(c, None)
        if es is not None: T[c] = es
    escribir(ARREGLOS, '\n'.join([l for l in L if l.startswith('#')] + [f'{a}:{b}|{t}' for (a, b), t in T.items()] + ['']).encode('utf-8'))
    return antes


def _aplicar(L):
    """L = [(id, k, texto)]"""
    por = {}
    for i, k, es in L: por.setdefault(i, {})[k] = es
    for i, ch in por.items(): doc(i).poner(ch)


def guardar(cambios, motivo=''):
    """cambios = [{id, k, antes, es}]. O entran todos o ninguno."""
    with candado:
        listos = []
        for c in cambios:
            d = doc(c['id']); f = fila(d, c['k']); es = c['es'].replace('\r', '').replace('\n', ' ').strip(' ') if d.grupo != 'menus' else c['es'].replace('\n', ' ')
            if f['fija']: raise ValueError('Ese texto no se puede editar')
            if f['es'] != c['antes']: raise Conflicto(f'{c["id"]} {c["k"]} cambió mientras tanto; vuelve a abrirlo')
            if es == f['es']: continue
            mal = raros(es)
            if mal: raise ValueError(letras(mal))
            if not es.strip(): raise ValueError('El texto no puede quedar vacío')
            if f.get('max') and len(r11.str_to_r11_bytes(es, 'es')) > f['max']: raise ValueError('No cabe en el espacio del juego')
            listos.append((d, c['k'], f['es'], es))
        _aplicar([(d.id, k, n) for d, k, a, n in listos])
        reg = [dict(id=d.id, k=k, antes=a, es=n) for d, k, a, n in listos]
        ant = _arreglos({(d.cap, k): n for d, k, a, n in listos if d.grupo == 'capitulos'}) if reg else {}
        for x in reg:
            if x['id'][:4] == 'cap:': x['arreglo'] = ant[(x['id'][4:], x['k'])]
        if reg:
            anotar(motivo=motivo, cambios=reg)
        return len(reg)


def anotar(**x):
    os.makedirs(ESTADO, exist_ok=True)
    with open(HISTORIAL, 'a', encoding='utf-8') as f: f.write(json.dumps(dict(t=time.time(), **x), ensure_ascii=False) + '\n')


def huella(p):
    return hashlib.md5(open(p, 'rb').read()).hexdigest() if os.path.exists(p) else None


def cambiar_imagen(p, b):
    """escribe la imagen p (b=None la quita) guardando la anterior para poder deshacer"""
    with candado:
        antes = None
        if os.path.exists(p):
            d = ESTADO + '/imagenes-anteriores'; os.makedirs(d, exist_ok=True)
            antes = f'{d}/{os.path.basename(p)[:-4]}_{time.time_ns()}.png'; escribir(antes, open(p, 'rb').read())
        if b is not None: os.makedirs(os.path.dirname(p), exist_ok=True); escribir(p, b)
        elif antes: os.remove(p)
        else: return
        anotar(imagen=p, antes=antes, huella=huella(p))


def historial():
    if not os.path.exists(HISTORIAL): return []
    return [json.loads(l) for l in open(HISTORIAL, encoding='utf-8') if l.strip()]


def deshacer():
    """revierte el ultimo guardado completo"""
    with candado:
        H = historial()
        if not H: return None
        u = H[-1]; quitar = lambda: escribir(HISTORIAL, ''.join(json.dumps(h, ensure_ascii=False) + '\n' for h in H[:-1]).encode('utf-8'))
        if 'imagen' in u:
            p = u['imagen']
            if huella(p) != u['huella']: raise Conflicto(f'{os.path.basename(p)} se cambió por fuera del editor; no la deshago')
            if u['antes']: escribir(p, open(u['antes'], 'rb').read())
            elif os.path.exists(p): os.remove(p)
            quitar(); return dict(n=1, imagen=os.path.basename(p)[:-4])
        for x in u['cambios']:
            if fila(doc(x['id']), x['k'])['es'] != x['es']:
                raise Conflicto(f'{x["id"]} {x["k"]} se cambió por fuera del editor; no lo deshago')
        _aplicar([(x['id'], x['k'], x['antes']) for x in u['cambios']])
        _arreglos({(x['id'][4:], x['k']): x['arreglo'] for x in u['cambios'] if x['id'][:4] == 'cap:'})
        quitar()
        return dict(n=len(u['cambios']), id=u['cambios'][0]['id'], k=u['cambios'][0]['k'])


def buscar(q, donde='es', mayus=False, palabra=False, por=None, tope=500):
    pat = re.escape(q)
    if palabra: pat = r'(?<!\w)' + pat + r'(?!\w)'
    rx = re.compile(pat, 0 if mayus else re.I); out, total = [], 0
    for i in DOCS:
        d = doc(i)
        for f in d.filas:
            if rx.search(f[donde]):
                total += 1
                if len(out) < tope:
                    x = dict(id=i, titulo=d.titulo, k=f['k'], es=f['es'], en=f['en'], jp=f['jp'])
                    if por is not None and donde == 'es': x['nuevo'] = rx.sub(lambda m: por, f['es'])
                    out.append(x)
    return dict(total=total, filas=out)
