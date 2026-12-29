# Never7 (PSP) — traducción al español

Traducción al español de Never7 -the end of infinity-, hecha sobre el parche inglés v0.3 y con ayuda de IA.

Parte de [Infinity-PSP-TL](https://github.com/bibarub/Infinity-PSP-TL): el guion en inglés y las herramientas
originales son de sus autores.

## Jugar

El parche y los pasos están en [`parche/`](parche/LEEME.md). Hace falta tu propia ISO del juego: aquí no hay ninguna.
¿Encontraste un error? Abre un *issue* con una captura.

## Estado

| Parte | Avance |
|---|---|
| Guion (222 capítulos, 39.271 bloques) | 100 % |
| Glosario (112 entradas), resúmenes, nombres, rutas y títulos | 100 % |
| Opciones, ayudas y mensajes del sistema (349) | 100 % |
| Botones, pestañas, ayuda de controles y tarjetas de día (imágenes) | 100 % |

Lo que sigue sin traducir porque el parche inglés tampoco lo traduce: 44 escenas de historias extra
(`USER*`, en japonés), las letras de las canciones y los textos que van dentro de los videos.

El guion completo se leyó y corrigió línea por línea contra el inglés (y el japonés cuando el inglés no era
claro), y después se pasaron comprobaciones automáticas de ortografía, signos, códigos y ancho de cuadro.

## Editor

```bash
herramientas/editor/abrir.sh
```

Se abre en el navegador y funciona sin internet. Sirve para editar guion, menús, glosario, mensajes e
imágenes, ver cómo quedan en el juego, buscar y reemplazar, deshacer y crear la ISO.
Guía: `herramientas/editor/LEEME.md`.

## Crear la ISO

```bash
bash es-work/build/hacer_iso_es.sh "juego_og/Never 7 - The End of Infinity (English v0.3).iso"
```

Hace falta Linux con `gcc`, `python3`, `numpy` y `Pillow`, y la ISO inglesa v0.3 en `juego_og/`.
El resultado es `es-build/Never7_ES_prueba.iso`. Detalles: `herramientas/compilar/LEEME.md`.

## Reglas de estilo

- Español neutro latinoamericano, trato de "tú". Se conservan los honoríficos y los nombres propios.
- Comillas `“ ”` por fuera y `‘ ’` por dentro. En los diálogos el juego ya pone las de fuera.
- Raya `―` (U+2015). No existen en la letra del juego `« »`, `—` ni `º`. Para porcentajes, `％`.
- Las mayúsculas con tilde (Á É Í Ó Ú Ñ Ü) **sí** se pueden usar.
- Los códigos `%K %N %P %TSnnn` deben quedar igual que en inglés.
- Cuadro de diálogo: 4 líneas de 420 px. El corte de línea es automático.

Más en `docs/GUIA_ESTILO.md` y `docs/GLOSARIO.md`.

## Dónde está cada cosa

| Carpeta o archivo | Para qué |
|---|---|
| `text/chapters-psp-n7/` | Guion por capítulo (JP/EN/CN/RU/ES): es lo que se compila |
| `es-work/tips_es_*.txt`, `menu_es.txt`, `sinopsis_es.txt`, `boot_es.txt` | Glosario, menús, resúmenes y mensajes |
| `es-work/imagenes/` | Imágenes en español (PNG); las dibuja `es-work/build/dibujar_es.py` |
| `es-work/build/` | Compilación (`herramientas/compilar/` es una copia) |
| `herramientas/editor/` | El editor |
| `herramientas/revisar/` | Revisión automática y lista de arreglos |
| `text/validar_es.py` | Validador de capítulos |

`text/other-psp-n7-es/` y las secciones `~es` de `text/tips-psp-n7.txt` se generan al compilar: no se editan a mano.
No se suben al repositorio las ISO, `es-build/`, `juego_og/` ni las carpetas `n7_*`.
