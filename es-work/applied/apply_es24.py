# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D2E.txt (19 bloques).
Ninguna linea EN lleva secuencias de control: ninguna ES debe llevarlas."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D2E.txt"

ES = [
    "De camino de vuelta, la expresión de todos era muy serena.",              # 1
    "Diríamos que la tensión del ambiente, de algún modo, se aflojó.",           # 2
    "A cada uno le embargaba el alivio de que todo hubiera salido bien.",        # 3
    "El rojo ardiente del atardecer probablemente también ayudó a calmar el ánimo de todos.",  # 4
    "Sin embargo...",                                                           # 5
    "Salvo yo, que probablemente seguía inquieto a mi manera.",                 # 6
    "Era por las palabras de Yuka justo antes de llegar al puerto...",          # 7
    "―Tengo una mala presentimiento.",                                          # 8
    "Tenía razón...",                                                           # 9
    "Al pensarlo, no dejaba de arrepentirme de no haberle hecho caso en aquel momento.",  # 10
    "Mientras camino, echo una mirada por encima del hombro.",                  # 11
    "Ahora mismo, Yuka sonríe feliz mientras charla con Izumi-san, que va a su lado.",  # 12
    "(Una mala presentimiento, eh...)",                                         # 13
    "Mi cabeza se nublaba, como envuelta en una niebla espesa...",              # 14
    "Cuando todos volvimos a Lunabeach, nos relajamos sin prisa en la terraza y seguimos charlando.",  # 15
    "Hablamos sobre lo que cada uno sentía y hacía cuando Saki fue tragada por aquella ola colosal, y sobre la hazaña heroica de Izumi-san al lanzarse al mar a salvarla.",  # 16
    "Izumi-san, sola en la cocina preparándonos la cena con lo que había, quizá sabe o no de todos los halagos que le dedican.",  # 17
    "Estábamos extasiados por volver a comer sus deliciosas recetas.",          # 18
    "A diez años vista, no me sorprendería que Izumi-san se convirtiera en cocinera de fama mundial.",  # 19
]

raw = open(PATH, "rb").read()
bom = raw.startswith(b"\xef\xbb\xbf")
txt = raw.decode("utf-8-sig")
lines = txt.split("\n")

n = 0
for i, l in enumerate(lines):
    if l.rstrip("\r") == "ES PLACEHOLDER":
        if n >= len(ES):
            print("ERROR: mas placeholders que traducciones"); sys.exit(1)
        suffix = "\r" if l.endswith("\r") else ""
        lines[i] = ES[n] + suffix
        n += 1

if n != len(ES):
    print("ERROR: %d placeholders, %d traducciones" % (n, len(ES))); sys.exit(1)

data = "\n".join(lines).encode("utf-8")
if bom:
    data = b"\xef\xbb\xbf" + data
open(PATH, "wb").write(data)
print("OK: %d lineas ES escritas" % n)
