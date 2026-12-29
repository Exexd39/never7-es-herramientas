#!/usr/bin/env python3
"""Editor de Never7 en español. Se abre en el navegador, pero todo funciona en este PC, sin internet.

  python3 herramientas/editor/editor.py               abrir el editor
  python3 herramientas/editor/editor.py --problemas   listar avisos (con --con-texto muestra tambien los textos)
  python3 herramientas/editor/editor.py --mejoras [--aplicar]   contar o aplicar las correcciones automaticas
  python3 herramientas/editor/editor.py --editar cambios.txt    lineas "cap:L1D1AA_1 54|texto nuevo"
  python3 herramientas/editor/editor.py --deshacer    deshacer el ultimo guardado
"""
import http.server, io, json, multiprocessing, os, re, subprocess, sys, threading, time, traceback, urllib.parse, webbrowser
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
ANCHOS = os.path.join(AQUI, '../../text/font/es-glyph-widths.txt')
if not os.path.exists(ANCHOS):
    sys.exit('Falta compilar una vez para sacar la letra del juego:\n  bash es-work/build/hacer_iso_es.sh')
import datos as D
import numpy as np
from PIL import Image
import gim, imagenes_es as IM

PUERTO = int(os.environ.get('N7_PUERTO', '7707'))
ISO = 'es-build/Never7_ES_prueba.iso'
GLIFOS = 'n7_font_es/glyphs'
CACHE_IMG = {}


# ---------------------------------------------------------------- letra del juego para la vista previa
def fuente():
    """atlas de 32 letras por fila + tabla letra -> [posicion, izquierda, derecha]"""
    tabla = D.r11._init_r11_charset('es')[1]; mapa, pos = {}, {}
    letras = [c for c in tabla if len(c) == 1 and os.path.exists(f'{GLIFOS}/{tabla[c][0]}.png')]
    for c in letras: pos.setdefault(tabla[c][0], len(pos))
    a = np.zeros(((len(pos) // 32 + 1) * 16, 512, 4), np.uint8); a[..., :3] = 255
    for i, n in pos.items():
        g = np.array(Image.open(f'{GLIFOS}/{i}.png').convert('L'))[:16, :16]
        y, x = n // 32 * 16, n % 32 * 16; a[y:y + g.shape[0], x:x + g.shape[1], 3] = g
    for c in letras:
        l, r = D.menus.W.get(tabla[c][0], (0, 15)); mapa[c] = [pos[tabla[c][0]], l, r]
    return png(a), mapa


def png(a):
    b = io.BytesIO(); Image.fromarray(a, 'RGBA').save(b, 'PNG'); return b.getvalue()


# ---------------------------------------------------------------- imagenes de los menus
def imagenes():
    if not CACHE_IMG:
        for a, L in IM.lista('n7_etc').items():
            for i, d in enumerate(L):
                if d: CACHE_IMG[f'{a}_{i:03}'] = IM.leer(d)
    return [dict(id=k, w=v.shape[1], h=v.shape[0], editada=os.path.exists(f'{IM.PNG}/{k}.png')) for k, v in CACHE_IMG.items()]


def leer_imagen(k, original):
    imagenes(); p = f'{IM.PNG}/{k}.png'
    if not original and os.path.exists(p): return open(p, 'rb').read()
    return png(CACHE_IMG[k])


def guardar_imagen(k, b):
    imagenes(); v = CACHE_IMG[k]; im = Image.open(io.BytesIO(b)).convert('RGBA')
    if im.size != (v.shape[1], v.shape[0]): raise ValueError(f'La imagen tiene que medir {v.shape[1]}x{v.shape[0]} y mide {im.width}x{im.height}')
    D.cambiar_imagen(f'{IM.PNG}/{k}.png', png(np.array(im)))


# ---------------------------------------------------------------- crear la ISO
class Obra:
    corriendo, ok, log, t0, t1 = False, None, '', 0, 0


def compilar():
    if Obra.corriendo: return
    Obra.corriendo, Obra.ok, Obra.log, Obra.t0 = True, None, '', time.time()

    def ir():
        try:
            p = subprocess.Popen(['bash', 'es-work/build/hacer_iso_es.sh'], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors='replace')
            for l in p.stdout: Obra.log = (Obra.log + l)[-20000:]
            Obra.ok = p.wait() == 0 and 'omitida ' not in Obra.log
        except Exception as e: Obra.ok, Obra.log = False, Obra.log + str(e)
        Obra.corriendo, Obra.t1 = False, time.time()
    threading.Thread(target=ir, daemon=True).start()


def estado():
    x = os.path.exists(ISO)
    return dict(corriendo=Obra.corriendo, ok=Obra.ok, log=Obra.log, seg=round((time.time() if Obra.corriendo else Obra.t1) - Obra.t0) if Obra.t0 else 0,
                iso=os.path.abspath(ISO) if x else None, fecha=os.path.getmtime(ISO) if x else None, historial=len(D.historial()))


def probar():
    if not os.path.exists(ISO): raise ValueError('Primero crea la ISO')
    subprocess.Popen(['flatpak', 'run', '--user', 'org.ppsspp.PPSSPP', os.path.abspath(ISO)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)


# ---------------------------------------------------------------- servidor
class Pagina(http.server.BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    def log_message(s, *a): pass

    def responder(s, b, tipo='application/json; charset=utf-8', cod=200):
        if not isinstance(b, bytes): b = json.dumps(b, ensure_ascii=False).encode()
        s.send_response(cod); s.send_header('Content-Type', tipo); s.send_header('Content-Length', str(len(b)))
        s.send_header('Cache-Control', 'no-store'); s.send_header('X-Content-Type-Options', 'nosniff'); s.end_headers(); s.wfile.write(b)

    def permitido(s):       # solo esta misma pagina, abierta en este PC
        return s.headers.get('Host') in (f'127.0.0.1:{PUERTO}', f'localhost:{PUERTO}')

    def atender(s, f):
        if not s.permitido(): return s.responder(dict(error='no permitido'), cod=403)
        try: f()
        except D.Conflicto as e: s.responder(dict(error=str(e)), cod=409)
        except (KeyError, StopIteration): s.responder(dict(error='No existe'), cod=400)
        except ValueError as e: s.responder(dict(error=str(e)), cod=400)
        except (BrokenPipeError, ConnectionResetError): pass
        except Exception as e: traceback.print_exc(); s.responder(dict(error=f'Fallo interno: {e}'), cod=500)

    def do_GET(s): s.atender(s.get)
    def do_POST(s): s.atender(s.post)

    def get(s):
        u = urllib.parse.urlsplit(s.path); q = dict(urllib.parse.parse_qsl(u.query)); r = u.path
        if r == '/': return s.responder(open(AQUI + '/editor.html', 'rb').read(), 'text/html; charset=utf-8')
        if r == '/fuente.png': return s.responder(fuente()[0], 'image/png')
        if r == '/api/fuente': return s.responder(fuente()[1])
        if r == '/api/docs': return s.responder([D.resumen(i) for i in D.DOCS])
        if r == '/api/doc': return s.responder(D.abrir(q['id']))
        if r == '/api/estado': return s.responder(estado())
        if r == '/api/imagenes': return s.responder(imagenes())
        if r == '/api/problemas': return s.responder(problemas(q.get('nivel', 'aviso')))
        m = re.fullmatch(r'/img/(original|actual)/([A-Z]+_\d+)\.png', r)
        if m: return s.responder(leer_imagen(m[2], m[1] == 'original'), 'image/png')
        s.responder(dict(error='No existe'), cod=404)

    def post(s):
        n = int(s.headers.get('Content-Length') or 0)
        if s.headers.get('X-Editor') != 'n7' or n > 20_000_000: return s.responder(dict(error='no permitido'), cod=403)
        b = s.rfile.read(n); r = s.path
        m = re.fullmatch(r'/api/imagen/([A-Z]+_\d+)', r)
        if m: guardar_imagen(m[1], b); return s.responder(dict(ok=True))
        j = json.loads(b or b'{}')
        if r == '/api/vista': return s.responder(D.vista(j['id'], j['k'], j['es']))
        if r == '/api/guardar': return s.responder(dict(ok=True, n=D.guardar(j['cambios'], j.get('motivo', ''))))
        if r == '/api/deshacer': return s.responder(dict(ok=True, hecho=D.deshacer()))
        if r == '/api/buscar': return s.responder(D.buscar(j['q'], j.get('donde', 'es'), j.get('mayus'), j.get('palabra'), j.get('por')))
        if r == '/api/restaurar': imagenes(); CACHE_IMG[j['id']]; D.cambiar_imagen(f"{IM.PNG}/{j['id']}.png", None); return s.responder(dict(ok=True))
        if r == '/api/compilar': compilar(); return s.responder(dict(ok=True))
        if r == '/api/probar': probar(); return s.responder(dict(ok=True))
        s.responder(dict(error='No existe'), cod=404)


def problemas(nivel):
    out = []
    for i in D.DOCS:
        r = D.resumen(i)
        if not (r['mejoras'] if nivel == 'mejora' else r['avisos'] + r['errores']): continue
        d = D.doc(i)
        for n, L in d.problemas().items():
            for v, m in L:
                if v == nivel or nivel == 'aviso' and v == 'error':
                    f = d.filas[n]; x = dict(id=i, titulo=d.titulo, k=f['k'], es=f['es'], en=f['en'], jp=f['jp'], nivel=v, msg=m)
                    if v == 'mejora': x['nuevo'] = m
                    out.append(x)
    return dict(total=len(out), filas=out)


def precargar():
    """revisa todos los textos repartidos entre varios nucleos (antes de abrir hilos)"""
    try:
        with multiprocessing.get_context('fork').Pool(min(8, os.cpu_count() or 1)) as p:
            for r in p.map(D.resumen, list(D.DOCS), chunksize=4): D.RES[r['id']] = r
    except (OSError, ValueError): pass      # sin fork (Windows): se revisan al abrir la pagina


def main():
    a = sys.argv[1:]
    if '--problemas' in a:
        P = problemas('aviso')['filas']
        for x in P: print(f'{x["id"]} {x["k"]}: {x["msg"]}' + (f'\n    {x["es"]}' if '--con-texto' in a else ''))
        return print(len(P), 'avisos')
    if '--mejoras' in a:
        P = problemas('mejora')['filas']
        if '--aplicar' in a:
            return print('corregidos', D.guardar([dict(id=x['id'], k=x['k'], antes=x['es'], es=x['nuevo']) for x in P], 'mejoras automáticas'))
        if '--con-texto' in a:
            for x in P: print(f'{x["id"]} {x["k"]}\n  - {x["es"]}\n  + {x["nuevo"]}')
        return print(len(P), 'mejoras')
    if '--editar' in a:
        L = [l.rstrip('\n').split('|', 1) for l in open(a[a.index('--editar') + 1], encoding='utf-8') if l.strip() and l[0] != '#']
        C = []
        for c, es in L:
            i, k = c.split(' ', 1); C.append(dict(id=i, k=k, antes=D.fila(D.doc(i), k)['es'], es=es))
        return print('cambiados', D.guardar(C, 'archivo ' + os.path.basename(a[a.index('--editar') + 1])))
    if '--deshacer' in a: return print(D.deshacer() or 'No hay nada que deshacer')
    url = f'http://127.0.0.1:{PUERTO}/'
    try: srv = http.server.ThreadingHTTPServer(('127.0.0.1', PUERTO), Pagina)
    except OSError: print('El editor ya estaba abierto:', url); return webbrowser.open(url) if '--sin-navegador' not in a else None
    precargar()
    print(f'Editor de Never7 abierto en {url}\nPara cerrarlo: Ctrl+C')
    if '--sin-navegador' not in a: threading.Timer(.4, webbrowser.open, [url]).start()
    try: srv.serve_forever()
    except KeyboardInterrupt: print()


if __name__ == '__main__': main()
