#!/bin/bash
# Construye una escena en español: escena.sh CAPITULO  (lo llama build_es.sh en paralelo)
# Escribe una linea "ok CAP" u "omitida CAP motivo".
set -e
c=$1; T=${ES_TOOLS:-es-work/build}; f=text/chapters-psp-n7/$c.txt; PY=python3
fin() { echo "omitida $c $1"; exit 0; }
[ -e n7_mac/$c.BIP ] || fin sin-escena
./bin/decompressbip n7_mac/$c.BIP n7_mac/$c.SCN >/dev/null
$T/extract_scene_text_lenient n7_mac/$c.SCN text/tmp-n7/mac-psp-jp/$c.txt >/dev/null 2>&1
$PY $T/drop_orphans.py text/tmp-n7/mac-psp-jp/$c.txt
if [ ! -e $f ]; then  # historia extra sin traducir: solo se cambian los nombres
  $PY $T/nombres_user.py text/tmp-n7/mac-psp-jp/$c.txt text/tmp-n7/mac-psp-es/$c.txt
else
  $PY $T/has_es.py $f || fin sin-español
  $PY py-src/translation_preproc.py -i $f -o text/tmp-n7/mac-psp-es/$c.txt -g n7 -t es 2>/tmp/es_pre_$c.log || fin error
  grep -q "line was empty" /tmp/es_pre_$c.log && fin formato
  $PY $T/check_counts.py $f text/tmp-n7/mac-psp-jp/$c.txt || fin no-cuadra
fi
$PY $T/repack_scene_es.py text/tmp-n7/mac-psp-es/$c.txt n7_mac/$c.SCN n7_mac_es/$c.SCN
# años y saltos que la version inglesa corrige a mano (ver pack-afs.sh)
case $c in
  SL2D4_3) $PY $T/bytes_fijos.py n7_mac_es/$c.SCN 05 160;;
  USER20A) $PY $T/bytes_fijos.py n7_mac_es/$c.SCN 13 16 1356 7928 8464;;
  USER20B) $PY $T/bytes_fijos.py n7_mac_es/$c.SCN 13 16 3352;;
esac
./bin/compressbip n7_mac_es/$c.SCN n7_mac_es/$c.BIP >/dev/null
rm n7_mac_es/$c.SCN
echo "ok $c"
