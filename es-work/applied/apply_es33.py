# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D3E_3.txt (49 bloques).
Ninguna linea EN lleva secuencias de control: ninguna ES debe llevarlas."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D3E_3.txt"

ES = [
    "De vuelta a mi cuarto, pensaba en Haruka.",                               # 1
    "Las palabras de Yuka también me inquietaban.",                             # 2
    "¿Haruka cree que es un ser especial?",                                    # 3
    "¡Qué barbaridad!",                                                         # 4
    "En ese momento, oí que alguien llamaba a la puerta.",                      # 5
    "Cuando contesto con un “está abierta” sin ganas, aparece Izumi-san.",       # 6
    "¿Puedo pasar?",                                                            # 7
    "Sí, adelante... ¿Qué pasa?",                                               # 8
    "Me contó lo del cuento de Haruka, Yuka-chan...",                           # 9
    "Sí, eso ya no importa... Solo nos cogió un poco de sorpresa al oír la verdad sobre Haruka... No, yo creo que Haruka es Haruka.",  # 10
    "Makoto-kun, ¿quieres pensar que no hay diferencia entre humanos y clones?",  # 11
    "¿Usted cree que sí la hay?",                                               # 12
    "No, pero hubo una época en que claramente se pensaba que sí.",             # 13
    "No, pero...!",                                                             # 14
    "Makoto-kun, ¿sabes cuál fue el detonante de que la fecundación de clones se volviera libre?",  # 15
    "No...",                                                                    # 16
    "Aún vigente la Ley de Control de Clones, un científico creó el clon de su hijo, muerto en un accidente. Solo quería volver a ver a su hijo, sin importar el precio...",  # 17
    "........",                                                                   # 18
    "Pero cuando su secreto se filtró, lo llevaron a juicio y en un principio le impusieron cadena perpetua. Se consideró un delito extremadamente grave...",  # 19
    "¿De tanto...?",                                                             # 20
    "Sin embargo, cuando se difundió el testimonio de aquel clon juvenil, la opinión pública se dio la vuelta por completo, hasta alcanzar la fuerza necesaria para enmendar la ley.",  # 21
    "¿Qué dijo ese clon?",                                                      # 22
    "“Papá no ha hecho nada malo. Estoy muy agradecido con papá. Porque papá es quien me dio esta vida...”",  # 23
    "Eso fue hace nueve años... Izumi-san, lo recuerda usted bastante bien.",   # 24
    "Mi padre es ahora mismo una autoridad en ingeniería genética. Yo... solo repito lo que me contó él.",  # 25
    "(¿Su padre es una autoridad en ingeniería genética...?)",                   # 26
    "...Morino...",                                                              # 27
    "...Morino...",                                                              # 28
    "...Morino... no puede ser...",                                              # 29
    "El padre de Izumi-san es...",                                              # 30
    "―¡¿El doctor Shigezo Morino!?",                                             # 31
    "Si no recuerdo mal, hace varias décadas el doctor Morino participó en el Proyecto Genoma Humano y fue quien descubrió el innovador método de análisis de la secuencia de ADN, ¿no?",  # 32
    "El mundo es pequeño... espera, ¡¡no es momento de pensar en eso!! Tengo que volver al tema...",  # 33
    "¿Pero esa época no ha pasado ya? Es cosa del pasado, ¿no? Ahora son libres. Humanos o clones, ya no hay nada de lo que preocuparse.",  # 34
    "Eso... quizá no sea del todo correcto.",                                    # 35
    "¿Eh?",                                                                     # 36
    "Una amiga mía también era un clon. Se llamaba Yumemi-chan, pero yo la llamaba Yume-chan... Cuando me confesó la verdad, tenía una cara muy solemne...",  # 37
    "Claro.",                                                                    # 38
    "Así que le dije a Yume-chan que no se preocupara, que Yume-chan era Yume-chan. De verdad lo pensaba. Al decirlo, la cara de Yume-chan se puso un poco triste.",  # 39
    "¿Por qué?",                                                                # 40
    "Ahora pienso que probablemente... Yume-chan sentía que de algún modo se perdía a sí misma.",  # 41
    "No lo entiendo...",                                                         # 42
    "Porque ella lo había aceptado. Aunque la ley dijera que estaba bien, los sentimientos de la gente no cambian tan fácilmente...",  # 43
    "Entonces, ¿habría estado mejor darle un trato especial?",                   # 44
    "No creería que fuera así, pero... hm, ¿habría debido hacerlo?",            # 45
    "Aunque me lo preguntes...",                                                # 46
    "Cierto... Pero para Yume-chan, ser un clon y que le dijeran que eso no importaba quizá fue un shock aún mayor.",  # 47
    "Se me acabaron las palabras de vuelta. Una vez más, Haruka apareció en mi mente.",  # 48
    "Así que entonces, ¿Haruka mintió cuando dijo que estaba contenta?",         # 49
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
