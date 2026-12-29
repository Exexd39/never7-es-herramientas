# Compilar la ISO en español (Never7 PSP)

Este método **no necesita la ISO japonesa**: parte de la ISO inglesa v0.3
(`juego_og/Never 7 - The End of Infinity (English v0.3).iso`) y reemplaza `mac.afs` (escenas y resúmenes),
`etc.afs` (letra e imágenes de los menús), `chr.afs` (tarjetas de día), `init.bin` (glosario y nombres) y
`BOOT.BIN`/`EBOOT.BIN` (mensajes del sistema).

## Uso (Linux, o la VM/WSL con gcc y python3)

```bash
bash es-work/build/hacer_iso_es.sh "juego_og/Never 7 - The End of Infinity (English v0.3).iso"
```

Resultado: `es-build/Never7_ES_prueba.iso` (cópiala a `ISO/` de la tarjeta de la PSP).

## Qué hace

1. Compila las herramientas C del repo (`src/`).
2. Extrae esos archivos de la ISO inglesa (`iso_patch.py --extract`).
3. `build_es.sh`:
   - fuente: añade 16 glifos (á é í ó ú ñ ü ¿ ¡ Á É Í Ó Ú Ñ Ü) en los huecos cirílicos
     564-579 (`make_es_glyphs.py`) y genera `text/charset-tables/r11-es-font-table.txt`;
   - escenas: solo los capítulos con al menos una línea ES. Las líneas `ES PLACEHOLDER`
     salen en inglés. `translation_preproc.py -t es` hace el ajuste de línea (`%N`) a
     420 px (variable `ES_WRAP_PX`), porque el BOOT.BIN de la v0.3 espera el texto ya cortado;
   - capítulos con formato roto o que no cuadran con la escena se omiten (quedan en inglés).
4. `iso_patch.py` escribe los archivos nuevos dentro de una copia de la ISO.

## Archivos
| Archivo | Para qué |
|---|---|
| `hacer_iso_es.sh` | Todo el proceso de una vez |
| `build_es.sh` | Construye `mac.afs` + `etc.afs` en español |
| `make_es_glyphs.py` | Dibuja los glifos con tilde a partir de las letras de la fuente |
| `afs_replace.py` | Reempaqueta un AFS reemplazando archivos por nombre |
| `iso_patch.py` | Extrae/reemplaza archivos dentro de la ISO |
| `extract_scene_text_lenient.c` | Extractor de textos que tolera cadenas huérfanas de la v0.3 |
| `repack_scene_es.py` | Reempaquetador de escenas que salta esas cadenas huérfanas |
| `escena.sh` | Construye una escena (se lanzan varias a la vez) |
| `textos_es.py` | Glosario, menús, resúmenes y mensajes de `BOOT.BIN` |
| `historial_asm.py` | Arreglo del programa: el historial ya no corta las líneas a 48 letras (lo usa `textos_es.py`) |
| `imagenes_es.py`, `gim.py` | Meten y sacan las imágenes de los menús |
| `dibujar_es.py` | Dibuja en español botones, ayuda y tarjetas de día (`es-work/imagenes/`) |
| `nombres_user.py`, `bytes_fijos.py`, `has_es.py`, `drop_orphans.py`, `check_counts.py` | Ayudantes |
