#!/bin/bash
# Imprime los bloques de un capítulo que todavía no tienen traducción
# (omite los repetidos y los que ya salen en xr_<CAP>.py).
# Uso: REPO=ruta/al/repo TL=carpeta_de_traducciones bash todo.sh CAPITULO
HERE="$(cd "$(dirname "$0")" && pwd)"
cd "${REPO:-.}"
python3 "$HERE/dump.py" "text/chapters-psp-n7/$1.txt" | grep -v "=dup" | XR="${TL:-.}/parts/xr_$1.py" python3 -c "
import sys,re,os
p=os.environ['XR']
xr=open(p).read() if os.path.exists(p) else ''
ks=set(re.findall(r'^(\d+):',xr,re.M))
for l in sys.stdin:
    if l.split('|')[0].split()[0] not in ks: print(l,end='')"
