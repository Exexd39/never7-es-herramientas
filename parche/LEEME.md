# Parche de Never7 en español

Aquí solo está el parche. La ISO del juego no se incluye ni se comparte: cada quien usa su propia copia.

1. Ten tu ISO de **Never 7 - The End of Infinity con el parche inglés v0.3 (ULJM-05433)**.
2. Aplica `Never7_ES.xdelta` con [Delta Patcher](https://github.com/marco-calautti/DeltaPatcher) o xdeltaUI. En Linux:
   ```bash
   xdelta3 -d -s "tu_juego.iso" Never7_ES.xdelta Never7_ES.iso
   ```
3. Abre la ISO nueva en PPSSPP, o cópiala a la carpeta `ISO` de una PSP con custom firmware.

Si el programa dice que el archivo no corresponde, tu ISO es distinta de la que usé. Para compararla:

| | Tamaño | SHA-1 |
|---|---|---|
| ISO de partida | 1255917568 bytes | `598555128848aacdb8e018ee2e3456ca99a6c7b4` |
| ISO en español | | `26b0dee2a984a1b29f97a0343e3f9438b5fae369` |

## Rehacer el parche

Después de cambiar textos y crear la ISO:

```bash
xdelta3 -e -f -9 -S none -A= -B 1500000000 -s "juego_og/Never 7 - The End of Infinity (English v0.3).iso" es-build/Never7_ES_prueba.iso parche/Never7_ES.xdelta
```
