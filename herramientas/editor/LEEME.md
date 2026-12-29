# Editor de Never7

```bash
herramientas/editor/abrir.sh
```

Se abre solo en `http://127.0.0.1:7707/`. Nada sale de tu PC. Para cerrarlo, Ctrl+C en la terminal.
La primera vez hay que haber creado la ISO una vez (de ahí sale la letra del juego).

## Qué hace cada cosa

- **Sin spoilers**: difumina los textos hasta que abres uno. Viene activado.
- **Lista de la izquierda**: menús, imágenes y los 222 capítulos. El número amarillo son avisos.
- **Editar un texto**: haz clic en él. Debajo sale cómo se verá en el juego; lo rojo no cabe.
  Ctrl+Enter guarda y pasa al siguiente, Ctrl+S guarda, Esc cancela.
- **Avisos**: textos que no caben, letras que el juego no tiene, códigos cambiados.
- **Correcciones**: signos, comillas y nombres fuera de estilo. Marcas cuáles aplicar.
- **Buscar**: en español, inglés o japonés. "Ver reemplazos" enseña el antes y el después de cada uno.
- **Deshacer**: deshace el último guardado entero, aunque fueran 200 cambios, y se puede repetir.
- **Imágenes**: arrastra para marcar una zona, "Limpiar zona" y escribe el texto nuevo. También puedes bajar
  el PNG, editarlo con otro programa y subirlo con el mismo tamaño.
- **Crear ISO** y **Probar**: arma `es-build/Never7_ES_prueba.iso` (unos 10 segundos) y la abre en PPSSPP.

## Desde la terminal

```bash
python3 herramientas/editor/editor.py --problemas             # avisos
python3 herramientas/editor/editor.py --mejoras --aplicar     # correcciones automáticas
python3 herramientas/editor/editor.py --editar cambios.txt    # líneas "cap:L1D1AA_1 54|texto nuevo"
python3 herramientas/editor/editor.py --deshacer
```

## Archivos

- `datos.py` lee, revisa, guarda y deshace los textos. `editor.py` es el servidor y `editor.html` la ventana.
- Los cambios del guion se anotan también en `herramientas/revisar/arreglos_9_editor.txt`, para que
  `revisar.py` no los pise. El historial de deshacer está en `es-build/editor/`.
- Guarda en los mismos archivos que usa la compilación. O entran todos los cambios de una vez o ninguno.
