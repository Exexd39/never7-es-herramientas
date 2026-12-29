#!/bin/bash
# Construye mac.afs y etc.afs en español a partir de los de la ISO inglesa v0.3.
# Uso (desde la raíz del repo):  ES_TOOLS=<dir es-tools> BASE=<dir con mac.afs etc.afs> ./build_es.sh
set -e
ES_TOOLS=${ES_TOOLS:-es-work/build}
BASE=${BASE:-es-build}
OUT=${OUT:-es-build/out}
PY=python3
[ -x $ES_TOOLS/extract_scene_text_lenient ] || gcc -std=c99 -O1 -Isrc -o $ES_TOOLS/extract_scene_text_lenient $ES_TOOLS/extract_scene_text_lenient.c
mkdir -p $OUT n7_mac n7_etc text/tmp-n7/mac-psp-jp text/tmp-n7/mac-psp-es n7_mac_es n7_etc_es
rm -f n7_mac_es/* n7_etc_es/* 2>/dev/null || true

# 1) desempaquetar la base inglesa
./bin/unpack_afs $BASE/mac.afs n7_mac/ >/dev/null
./bin/unpack_afs $BASE/etc.afs n7_etc/ >/dev/null

# 2) fuente con á é í ó ú ñ ü ¿ ¡
./bin/decompressbip n7_etc/FONT00.FOP n7_etc/FONT00.FNT >/dev/null
rm -rf n7_font_es && mkdir n7_font_es && cd n7_font_es
$PY ../py-src/extract_font.py pnghalf ../n7_etc/FONT00.FNT >/dev/null
$PY ../$ES_TOOLS/make_es_glyphs.py glyphs
$PY ../py-src/extract_font.py repack glyphs/ >/dev/null
cd ..
./bin/compressbip n7_font_es/FONT00.NEW n7_etc_es/FONT00.FOP >/dev/null
# las imagenes van en segundo plano, mientras se arman los textos (se espera y se revisa al final)
{ $PY $ES_TOOLS/imagenes_es.py aplicar n7_etc n7_etc_es && $PY $ES_TOOLS/afs_replace.py $BASE/etc.afs $OUT/etc.afs n7_etc_es; } & IMG=$!
{ rm -rf n7_chr_es && mkdir n7_chr_es && $PY $ES_TOOLS/imagenes_es.py dias $BASE/chr.afs n7_chr_es && $PY $ES_TOOLS/afs_replace.py $BASE/chr.afs $OUT/chr.afs n7_chr_es; } & DIAS=$!
cp n7_font_es/glyphs/glyph_data.txt text/font/es-glyph-widths.txt

# 3) textos de menu (antes que las escenas: de aqui salen los nombres de quien habla)
$PY $ES_TOOLS/textos_es.py

# 4) capítulos traducidos + historias extra sin traducir (solo nombres), en paralelo
R=$(mktemp); export ES_TOOLS
{ ls text/chapters-psp-n7/ | sed 's/\.txt$//'; ls n7_mac | sed -n 's/^\(USER[0-9].*\)\.BIP$/\1/p'; } | sort -u \
  | xargs -P "${JOBS:-$(( ($(nproc) + 1) / 2 ))}" -n 1 bash $ES_TOOLS/escena.sh > $R
built=$(grep -c '^ok ' $R || true)
echo "Escenas construidas: $built"
[ $built -gt 0 ] || { echo "ERROR: no se construyó ninguna escena (mira /tmp/es_pre_*.log)"; exit 1; }
grep '^omitida' $R || true; rm -f $R

# 5) atajos, historias extra, glosario, nombres y mensajes del sistema
for f in SHORTCUT APPEND; do
  ./bin/decompressbip n7_mac/$f.BIP n7_mac/$f.SCN >/dev/null
  GAME=n7 $PY py-src/apply_shortcuts_translation.py text/other-psp-n7-es/$f.SCN.txt n7_mac/$f.SCN n7_mac_es/$f.SCN es $([ $f = APPEND ] && echo -a) >/dev/null
  ./bin/compressbip n7_mac_es/$f.SCN n7_mac_es/$f.BIP >/dev/null; rm n7_mac_es/$f.SCN
done
./bin/decompressbip $BASE/init.bin $BASE/init.dec >/dev/null
$PY py-src/apply_init_translation.py text/other-psp-n7-es/init.bin.utf8.txt $BASE/init.dec $OUT/init.dec -l es -g n7 -t text/tips-psp-n7.txt
./bin/compressbip $OUT/init.dec $OUT/init.bin >/dev/null
$PY $ES_TOOLS/textos_es.py --boot $BASE/BOOT.BIN $OUT/BOOT.BIN
$PY $ES_TOOLS/afs_replace.py $BASE/mac.afs $OUT/mac.afs n7_mac_es

wait $IMG || { echo 'ERROR: fallaron las imagenes de los menus'; exit 1; }
wait $DIAS || { echo 'ERROR: fallaron las tarjetas de dia'; exit 1; }
ls -la $OUT
