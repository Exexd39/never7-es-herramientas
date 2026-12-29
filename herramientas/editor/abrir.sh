#!/bin/sh
# Abre el editor de Never7 en el navegador.
cd "$(dirname "$0")/../.." && exec python3 herramientas/editor/editor.py "$@"
