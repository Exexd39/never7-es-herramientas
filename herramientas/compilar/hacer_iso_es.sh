#!/bin/bash
# Genera la ISO en español de Never7 a partir de la ISO inglesa v0.3.
# Requisitos (Linux): bash, gcc, python3.  Uso, desde la raíz del repo:
#   bash es-work/build/hacer_iso_es.sh "juego_og/Never 7 - The End of Infinity (English v0.3).iso"
# Resultado: es-build/Never7_ES_prueba.iso
set -e
SRC_ISO=${1:-"juego_og/Never 7 - The End of Infinity (English v0.3).iso"}
OUT_ISO=${2:-es-build/Never7_ES_prueba.iso}
B=es-work/build
mkdir -p es-build/base es-build/out bin
echo "== 1/4 Compilando herramientas"
C="-std=c99 -O1"
for t in unpack_afs:unpack_afs.c decompressbip:"decompressbip.c lzss.c" compressbip:"compressbip.c lzss.c" extract_scene_text:extract_scene_text.c; do
  n=${t%%:*}; srcs=${t#*:}; [ -x bin/$n ] || gcc $C -o bin/$n $(for s in $srcs; do echo src/$s; done)
done
gcc $C -Isrc -o $B/extract_scene_text_lenient $B/extract_scene_text_lenient.c
echo "== 2/4 Extrayendo archivos de la ISO inglesa"
python3 $B/iso_patch.py --extract "$SRC_ISO" es-build/base /PSP_GAME/USRDIR/mac.afs /PSP_GAME/USRDIR/etc.afs \
  /PSP_GAME/USRDIR/init.bin /PSP_GAME/USRDIR/chr.afs /PSP_GAME/SYSDIR/BOOT.BIN
echo "== 3/4 Construyendo textos y fuente en español"
ES_TOOLS=$B BASE=es-build/base OUT=es-build/out bash $B/build_es.sh
echo "== 4/4 Creando la ISO parcheada"
# se arma aparte y se cambia al final: asi no molesta si el emulador tiene abierta la anterior
TMP_ISO="$OUT_ISO.nueva"
cp --reflink=auto "$SRC_ISO" "$TMP_ISO"
python3 $B/iso_patch.py "$TMP_ISO" /PSP_GAME/USRDIR/mac.afs es-build/out/mac.afs /PSP_GAME/USRDIR/etc.afs es-build/out/etc.afs \
  /PSP_GAME/USRDIR/init.bin es-build/out/init.bin /PSP_GAME/USRDIR/chr.afs es-build/out/chr.afs \
  /PSP_GAME/SYSDIR/BOOT.BIN es-build/out/BOOT.BIN /PSP_GAME/SYSDIR/EBOOT.BIN es-build/out/BOOT.BIN
mv -f "$TMP_ISO" "$OUT_ISO"
echo "Listo: $OUT_ISO"
