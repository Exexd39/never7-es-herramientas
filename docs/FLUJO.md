# Flujo de trabajo

## 1. Preparar un capítulo

Los capítulos están en `text/chapters-psp-n7/<CAPITULO>.txt`. Cada bloque tiene 5 líneas:
japonés, inglés, chino, ruso y español. El repo de arriba (bibarub) trae 4 líneas;
`add_es.py` agrega la línea `ES PLACEHOLDER` y deja el archivo en UTF-8 con BOM y CRLF.

```bash
python3 herramientas/traducir/add_es.py text/chapters-psp-n7/CAPITULO.txt
```

## 2. Ver qué falta traducir

```bash
REPO=. python3 herramientas/traducir/dump.py text/chapters-psp-n7/CAPITULO.txt
```

Imprime `número|personaje|texto en inglés`. `=dupN` marca bloques repetidos (se llenan solos).

- `xref.py` busca frases que ya traduciste en otros capítulos y arma `parts/xr_CAPITULO.py`.
- `todo.sh` muestra solo lo que todavía falta (sin repetidos ni lo que ya está en xref).

## 3. Escribir la traducción

Un archivo `es_CAPITULO.py` con un diccionario `ES = {número_de_bloque: "texto"}`.
Se traduce **por posición de bloque**, nunca contando placeholders.
`FILL_DUPES = True` copia la traducción a los bloques repetidos.

```python
FILL_DUPES = True
ES = {
0: "Texto del bloque 0.",
1: "Texto del bloque 1.",
}
```

## 4. Aplicar

```bash
python3 herramientas/traducir/apply_positional.py text/chapters-psp-n7/CAPITULO.txt es_CAPITULO.py
```

Revisa que los códigos (`%K %N %P %W %TSnnn`) sean iguales al inglés y rechaza caracteres
que la fuente no tiene. Si hay error, no escribe nada.

## 5. Compilar solo lo que cambió

```bash
REPO=. bash herramientas/compilar/build_sel.sh BASE/mac.afs NUEVO/mac.afs CAP1 CAP2 ...
python3 herramientas/traducir/chk_lines.py text/tmp-n7/mac-psp-es/CAP*.txt   # páginas de más de 5 líneas
```

Para todo desde cero: `bash es-work/build/hacer_iso_es.sh "ruta/a/la/ISO_inglesa.iso"`.

## 6. Meter el mac.afs en la ISO

Siempre sobre una **copia** de la ISO, y con PPSSPP cerrado (si no, da "Permission denied").

- Linux/WSL: `python3 iso_patch.py copia.iso /PSP_GAME/USRDIR/mac.afs mac.afs`
- Windows sin Python:
  `.\iso_patch.ps1 -Iso copia.iso -IsoPath /PSP_GAME/USRDIR/mac.afs -Local mac.afs`

Para `etc.afs` (la fuente) es igual, cambiando la ruta.

## Notas

- El ajuste de línea automático (370 px, variable `ES_WRAP_PX`) está en
  `py-src/translation_preproc.py` de tu repo local; necesita `text/font/es-glyph-widths.txt`.
- La fuente tiene á é í ó ú ñ ü ¿ ¡ en los huecos 564-579 (`make_es_glyphs.py`).
- Al probar en PPSSPP, un toque corto de tecla a veces no se registra: mantenla ~0,2 s.
