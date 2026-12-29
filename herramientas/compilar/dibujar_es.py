#!/usr/bin/env python3
"""Dibuja en español los textos de los menus y guarda los PNG en es-work/imagenes/.

  dibujar_es.py            crea los que falten (no toca los que ya existen: pueden estar editados a mano)
  dibujar_es.py --todo     los vuelve a dibujar todos
Letras: Nimbus Roman, Noto Sans y Z003 (libres; en Void: fonts gsfonts, noto-fonts-ttf).
"""
import os, sys
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import imagenes_es as IM

K = 8       # se dibuja a 8x y se reduce
def letra(*c):
    for d in ('/usr/share/fonts/TTF/', '/usr/share/fonts/OTF/', '/usr/share/fonts/noto/', '/usr/share/fonts/TTF/liberation/'):
        for n in c:
            if os.path.exists(d + n): return d + n
    sys.exit('Falta la letra ' + c[0])
SERIF = letra('NimbusRoman-BoldItalic.ttf', 'NimbusRoman-BoldItalic.otf', 'LiberationSerif-BoldItalic.ttf')
SANS, CURSIVA = letra('NotoSans-Medium.ttf'), letra('Z003-MediumItalic.ttf', 'Z003-MediumItalic.otf')
MARINO = (0, 38, 78)


def mascara(tam, t, fuente, px, x, base, alin='i', ancho=None, esp=0, grosor=0):
    """mascara (0-255) del texto a tamano K. x segun alin: i=izquierda c=centro d=derecha; base = linea de base"""
    f = ImageFont.truetype(fuente, round(px * K)); w = sum(f.getlength(c) for c in t) if esp else f.getlength(t)
    w += esp * K * (len(t) - 1); m = Image.new('L', (int(w) + 40 * K, tam[1] * K), 0); d = ImageDraw.Draw(m); cx = 20 * K
    for c in (t if esp else [t]):
        d.text((cx, base * K), c, font=f, fill=255, anchor='ls', stroke_width=round(grosor * K)); cx += f.getlength(c) + esp * K
    r = min(1, ancho * K / w) if ancho else 1
    if r < 1: m = m.resize((round(m.width * r), m.height), Image.LANCZOS)
    w *= r; ini = x * K - (0 if alin == 'i' else w / 2 if alin == 'c' else w) - 20 * K * r
    o = Image.new('L', (tam[0] * K, tam[1] * K), 0); o.paste(m, (round(ini), 0)); return o


def chica(m): return np.asarray(m.reduce(K), np.float64) / 255


def poner(a, color, alfa):
    """pinta color con esa cobertura encima de a (RGBA)"""
    b = a.astype(np.float64); al = b[..., 3] / 255; c = np.broadcast_to(np.asarray(color, np.float64), b[..., :3].shape)
    n = alfa + al * (1 - alfa); s = np.where(n > 0, n, 1)
    b[..., :3] = (c * alfa[..., None] + b[..., :3] * (al * (1 - alfa))[..., None]) / s[..., None]; b[..., 3] = n * 255
    return np.clip(b.round(), 0, 255).astype(np.uint8)


def con_borde(a, borde=MARINO, relleno=(255, 255, 255), g=1.3, suave=.6, **k):
    tam = (a.shape[1], a.shape[0])
    b = mascara(tam, grosor=g, **k).filter(ImageFilter.GaussianBlur(suave * K))
    b = b.point(lambda v: min(255, int(v * 1.5)))
    return poner(poner(a, borde, chica(b)), relleno, chica(mascara(tam, **k)))


def limpiar(a, x0, y0, x1, y1):
    """borra la zona repitiendo, fila por fila, el fondo de los dos lados"""
    iz, de = a[y0:y1, x0 - 1:x0].astype(float), a[y0:y1, x1:x1 + 1].astype(float)
    f = ((np.arange(x1 - x0) + 1) / (x1 - x0 + 1))[None, :, None]
    a[y0:y1, x0:x1] = (iz * (1 - f) + de * f).round()


def titulo(a):
    T = ['Nueva partida', 'Continuar', 'Sistema', 'Ayuda', 'Extras', 'Última partida', 'Cargar', 'Carga rápida', 'Guardar sistema',
         'Cargar sistema', 'Opciones', 'Galería', 'Música', 'Registro', None, 'Salir', 'Historial', 'Historias extra', 'Videos', 'Glosario', 'Atajos']
    for i, t in enumerate(T):
        if not t: continue
        for x in (0, 128):
            f = a[i * 24:i * 24 + 24, x:x + 128].copy(); limpiar(f, 14, 0, 114, 24)
            a[i * 24:i * 24 + 24, x:x + 128] = con_borde(f, t=t, fuente=SERIF, px=16.5, x=64, base=15, alin='c', ancho=100)
    return a


def cabecera(t, x=37):
    def f(a): limpiar(a, x - 5, 0, 162, 24); return con_borde(a, t=t, fuente=SERIF, px=15.5, x=x, base=19, esp=1, ancho=140)
    return f


def opciones(a): limpiar(a, 60, 0, 161, 24); return con_borde(a, t='OPCIONES', fuente=SERIF, px=14.5, x=160, base=15, alin='d', esp=1.4)


def pestanas(a):
    for i, t in enumerate(['Pantalla', 'Sonido', 'Mensajes', 'Modo automático', 'Otros']):
        f = a[i * 24:i * 24 + 24].copy(); f[:, 22:] = 0
        a[i * 24:i * 24 + 24] = con_borde(f, t=t, fuente=SANS, px=14, x=25, base=17, ancho=130)
    return a


def etiquetas(T, flechas=()):
    def f(a):
        for i, t in enumerate(T):
            x = 13.5 if i in flechas else 2
            z = a[i * 16:i * 16 + 16]; z[:, 13 if i in flechas else 0:] = 0
            m = chica(mascara((48, 16), t, SERIF, 13.5, x, 12, ancho=46.5 - x, grosor=.18)); z[:] = poner(z, (255, 255, 255), m); z[z[..., 3] == 0] = 0
        return a
    return f


def avisos(a):
    a[:] = 0
    for i, t in enumerate(['Auto', 'Pausa', 'Revisar', 'Seguir', 'Al azar', 'Saltar', 'Saltar todo', 'Novedad', 'Guardado', 'Elegir']):
        a[i * 16:i * 16 + 16] = poner(a[i * 16:i * 16 + 16], (255, 255, 255), chica(mascara((56, 16), t, SERIF, 12.5, 28, 10.5, 'c', 47, grosor=.2)))
    return a


def numeros(a):
    a[:] = 0        # las pestañas del glosario eran silabas japonesas
    for i in range(10): a[i * 16:i * 16 + 16] = poner(a[i * 16:i * 16 + 16], (255, 255, 255), chica(mascara((16, 16), str(i + 1), SANS, 13, 6, 10.5, 'c', 12, grosor=.15)))
    return a


def cargando(a):
    a[:] = 0; an = '#' * 12; pie = '#####    ###'; arr = '  ' + '#' * 10; lad = '  ###    ###'; med = ' ####    ###'
    F = dict(C=[arr] * 2 + ['  ###'] * 3 + [' ####'] + ['#####'] * 4 + [an] * 2, A=['  ########'] * 2 + ['  ###  ###'] * 3 + [an] * 2 + [pie] * 5,
             R=[arr] * 2 + [lad] * 3 + ['##########'] * 2 + [pie] * 5, G=[arr] * 2 + [lad] + ['  ###'] * 2 + ['#####  #####'] * 2 + [pie] * 3 + [an] * 2,
             N=[arr] * 2 + [lad] * 3 + [med] + [pie] * 6, D=['  ########'] * 2 + ['  ###  #####'] + [lad] * 2 + [med] + [pie] * 4 + [an] * 2, O=[arr] * 2 + [lad] * 3 + [med] + [pie] * 4 + [an] * 2)
    F['.'] = [''] * 9 + ['###'] * 3
    for k, c in enumerate('CARGANDO.'):
        for y, l in enumerate(F[c]):
            for x, v in enumerate(l):
                if v == '#': a[y, k * 14 + x] = 255
    return a


def pulsa(a):
    al = a[..., 3] > 0; y = np.where(al.any(1))[0]; a[:] = 0; tam = (a.shape[1], a.shape[0]); k = dict(t='Pulsa START', fuente=SERIF, px=25, x=tam[0] / 2, base=22, alin='c')
    som = mascara(tam, grosor=2, **k); som = ImageChops.offset(som, round(1.6 * K), round(1.8 * K)).filter(ImageFilter.GaussianBlur(.6 * K))
    a = poner(a, (24, 24, 150), chica(som) * .9); a = poner(a, (255, 255, 255), chica(mascara(tam, grosor=1.7, **k)))
    f = np.clip((np.arange(tam[1]) - 5) / 17, 0, 1)[:, None, None]; g = np.array([0, 190, 255]) * (1 - f) + np.array([0, 40, 255]) * f
    return poner(a, np.broadcast_to(g, a.shape[:2] + (3,)), chica(mascara(tam, **k)))


def difuminar(a, mal, veces=400):
    """rellena los pixeles marcados con el promedio de sus vecinos buenos"""
    b = a[..., :3].astype(float); ok = ~mal; w = ok.astype(float); b[mal] = 0
    for _ in range(veces):
        s = np.zeros_like(b); n = np.zeros_like(w)
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            s += np.roll(b * w[..., None], (dy, dx), (0, 1)); n += np.roll(w, (dy, dx), (0, 1))
        m = mal & (n > 0); b[m] = s[m] / n[m][:, None]; w[m] = 1
    a[..., :3] = b.round()


def controles(a):
    limpiar(a, 26, 4, 172, 24); a = con_borde(a, t='Controles', fuente=SERIF, px=15.5, x=30, base=19, esp=1)
    c = a[..., :3].astype(int); lum = c.max(2); mal = np.zeros(lum.shape, bool)
    fondo = np.asarray(Image.fromarray(lum.astype(np.uint8)).filter(ImageFilter.MedianFilter(21)), int)
    zona = np.zeros_like(mal); zona[46:184, 24:458] = True; zona[184:198, 24:299] = True; zona[198:262, 24:279] = True
    mal = zona & (abs(lum - fondo) > 14); g = Image.fromarray((mal * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)); mal = np.asarray(g) > 0
    difuminar(a, mal & zona)
    F = [('Cruceta', 'Mover el cursor, elegir y desplazar el historial'), ('Botón ○', 'Avanzar el texto y confirmar'),
         ('Botón ×', 'Cancelar y ocultar la ventana de texto'), ('', 'Detener el modo automático o el salto'), ('Botón △', 'Abrir el historial'),
         ('Botón □', 'Abrir el menú del sistema'), ('Botón L', 'Activar o quitar el modo automático'), ('Botón R', 'Saltar el texto mientras lo mantienes'),
         ('Botón START', 'Activar o quitar el salto'), ('Stick arriba/abajo', 'Mover la imagen'), ('Stick izq./der.', 'Abrir los atajos')]
    tam = (a.shape[1], a.shape[0])
    def linea(t, x, y, px=12.5, ancho=None):
        # los simbolos de los botones no estan en Noto Sans: se dibujan aparte
        a[y - 16:y + 7] = con_borde(a[y - 16:y + 7], g=.9, suave=.5, borde=(0, 30, 45), t=t, fuente=SANS, px=px, x=x, base=16, ancho=ancho)
    for i, (b, t) in enumerate(F):
        y = 66 + 16 * i
        if b:
            sim = b[-1] if b[-1] in '○×△□' else ''; n = b.rstrip('○×△□'); linea(n, 30, y); f = ImageFont.truetype(SANS, 100); x = 30 + f.getlength(n) * .125
            if sim:
                m = Image.new('L', (tam[0] * K, 23 * K), 0); d = ImageDraw.Draw(m); q = [(x + .5) * K, 7 * K, (x + 9.5) * K, 16 * K]; g = round(1.2 * K)
                if sim == '○': d.ellipse(q, outline=255, width=g)
                if sim == '□': d.rectangle(q, outline=255, width=g)
                if sim == '×': d.line(q, fill=255, width=g); d.line([q[0], q[3], q[2], q[1]], fill=255, width=g)
                if sim == '△': d.line([(q[0], q[3]), ((q[0] + q[2]) / 2, q[1]), (q[2], q[3]), (q[0], q[3]), ((q[0] + q[2]) / 2, q[1])], fill=255, width=g, joint='curve')
                b2 = m.filter(ImageFilter.GaussianBlur(.6 * K)).point(lambda v: min(255, v * 3))
                a[y - 16:y + 7] = poner(poner(a[y - 16:y + 7], (0, 30, 45), chica(b2)), (255, 255, 255), chica(m)); x += 11
            if x + 6 < 150: a[y - 5:y - 4, int(x) + 6:150, :3] = (70, 170, 225)
        linea(t, 155, y, ancho=296 if y < 190 else 125)
    linea('* Con los atajos abiertos, pulsa el botón que', 40, 246, 11, 232); linea('se ve en pantalla para ir a esa función.', 47, 259, 11, 228)
    return a


def dia(n, s):
    def f(a):
        op = a[a[..., 3] > 250][:, :3]; oscuro = op[op.sum(1).argsort()[:max(1, len(op) // 4)]].mean(0)
        a[:] = 0; tam = (a.shape[1], a.shape[0]); x = 6
        for t, px, base, sep in ((str(n), 56, 48, 10), ('de abril', 47, 48, 12), (s, 34, 48, 0)):
            k = dict(t=t, fuente=CURSIVA, px=px, x=x, base=base); a = poner(a, (255, 255, 255), chica(mascara(tam, grosor=1.6, **k).filter(ImageFilter.GaussianBlur(.5 * K))))
            a = poner(a, oscuro, chica(mascara(tam, grosor=.3, **k))); x += ImageFont.truetype(CURSIVA, 100).getlength(t) * px / 100 + sep
        assert x < tam[0], ('no cabe', n, x)
        return a
    return f


TODO = {'TEX_022': avisos, 'TIPS_005': numeros, 'BOOT_000': cargando, 'TITLE_000': titulo, 'TITLE_001': pulsa, 'HELP_000': controles, 'OPTION_005': pestanas,
        'INFO_002': opciones, 'OPTION_002': opciones, 'TIPS_001': opciones, 'TEXT_003': opciones,
        'INFO_006': cabecera('Editar datos'), 'INFO_007': cabecera('Cargar'), 'INFO_008': cabecera('Carga rápida'), 'INFO_009': cabecera('Guardar'),
        'INFO_010': cabecera('Atajos'), 'INFO_011': cabecera('Historias extra'), 'ALBUM_001': cabecera('Galería', 29), 'ALBUM_005': cabecera('Videos', 29), 'MUSIC_001': cabecera('Música', 29),
        'INFO_005': etiquetas(['Editar', 'Título', 'Info', 'Cargar', 'Guardar', 'Rápida', 'Borrar', 'Bloquear', 'Lista', 'Ordenar'], (3, 4)),
        'OPTION_006': etiquetas(['Volver', 'Probar', 'Ayuda', 'Original', 'Cambiar']),
        'TEXT_001': etiquetas(['Voz', 'Auto', 'Parar', 'Cargar', 'Todo', 'Elegir', 'Título', 'Voz', 'Leído', 'Nuevo', 'Sistema', 'Borrar']),
        'TIPS_006': etiquetas(['Cambiar', 'Palabra', 'Siguiente', 'Atrás', 'Volver']),
        'ALBUM_003': etiquetas(['Siguiente', 'Volver', 'Salir', 'Tamaño', 'Sin menú', 'Mover', 'Zoom', 'Marcar', 'Marcar todo', 'Página']),
        'MUSIC_003': etiquetas(['Original', 'Repetir', 'Mezclar', 'Volumen', 'Programar', 'Quitar', 'Tocar', 'Parar', 'Ayuda', 'Salir', 'Analizador'])}
for _n, _s in enumerate(['lun.', 'mar.', 'mié.', 'jue.', 'vie.', 'sáb.', 'dom.'], 1): TODO[f'CALEN_{_n:03}'] = dia(_n, _s)

def hacer(x):
    k, a = x; Image.fromarray(TODO[k](a.copy()), 'RGBA').save(f'{IM.PNG}/{k}.png')


if __name__ == '__main__':
    import multiprocessing
    L = IM.lista(sys.argv[sys.argv.index('--etc') + 1] if '--etc' in sys.argv else 'n7_etc'); os.makedirs(IM.PNG, exist_ok=True); T = []
    for k in TODO:
        if os.path.exists(f'{IM.PNG}/{k}.png') and '--todo' not in sys.argv: continue
        a, i = k.split('_')
        if a in L: T.append((k, IM.leer(L[a][int(i)])))
        else: print('sin original:', k)
    with multiprocessing.get_context('fork').Pool(min(8, os.cpu_count() or 1)) as p: p.map(hacer, T, chunksize=1)
    print('imagenes dibujadas:', len(T))
