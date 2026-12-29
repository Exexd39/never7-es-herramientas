#!/bin/bash
# Reconstruye solo las escenas indicadas sobre un mac.afs base (que ya trae Días 1-4)
# Uso: build_sel.sh BASE_MAC OUT_MAC CAP1 CAP2 ...
set -e
cd "${REPO:-.}"
BASE=$1; OUTF=$2; shift 2
ES_TOOLS=es-work/build; PY=python3
rm -rf n7_mac_es; mkdir -p n7_mac_es
for c in "$@"; do
  f=text/chapters-psp-n7/$c.txt
  ./bin/decompressbip n7_mac/$c.BIP n7_mac/$c.SCN >/dev/null
  $ES_TOOLS/extract_scene_text_lenient n7_mac/$c.SCN text/tmp-n7/mac-psp-jp/$c.txt >/dev/null 2>&1
  $PY $ES_TOOLS/drop_orphans.py text/tmp-n7/mac-psp-jp/$c.txt
  $PY py-src/translation_preproc.py -i $f -o text/tmp-n7/mac-psp-es/$c.txt -g n7 -t es 2>/tmp/es_pre_$c.log || { echo "ERR $c"; cat /tmp/es_pre_$c.log; exit 1; }
  grep -q "line was empty" /tmp/es_pre_$c.log && { echo "FORMATO $c"; exit 1; }
  $PY $ES_TOOLS/check_counts.py $f text/tmp-n7/mac-psp-jp/$c.txt || { echo "NO-CUADRA $c"; exit 1; }
  $PY $ES_TOOLS/repack_scene_es.py text/tmp-n7/mac-psp-es/$c.txt n7_mac/$c.SCN n7_mac_es/$c.SCN
  ./bin/compressbip n7_mac_es/$c.SCN n7_mac_es/$c.BIP >/dev/null
  rm n7_mac_es/$c.SCN
  echo "ok $c"
done
$PY $ES_TOOLS/afs_replace.py $BASE $OUTF n7_mac_es
