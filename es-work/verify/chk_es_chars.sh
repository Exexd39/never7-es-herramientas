#!/bin/bash
# Revisa caracteres prohibidos en un fichero es_*.py de traducción.
# Uso: bash chk_es_chars.sh <ruta/al/es_ALGO.py>
f="$1"
echo "--- U+2014 (—):"
grep -n '—' "$f" || echo "  ninguna"
echo "--- mayusculas acentuadas:"
grep -n '[ÁÉÍÓÚÑÜ]' "$f" || echo "  ninguna"
echo "--- comillas prohibidas:"
grep -n '[«»]' "$f" || echo "  ninguna"
echo "--- º (usar 'noveno grado', 'séptimo', etc.):"
grep -n 'º' "$f" || echo "  ninguna"
