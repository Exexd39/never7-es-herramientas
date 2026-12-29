# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D2N_2.txt (41 bloques).
Ninguna linea EN lleva secuencias de control: ninguna ES debe llevarlas."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D2N_2.txt"

ES = [
    "Bueno, buenas noches, Izumi-san, Kurumi-chan.",                            # 1
    "Buenas noches. Tengan cuidado de camino a casa, ¿eh?",                     # 2
    "Izumi-san recupera su expresión amable de siempre.",                       # 3
    "¡Chauchau♪!",                                                               # 4
    "Kurumi tampoco sigue quejándose y no le veo ninguna pinta de mal humor.",   # 5
    "Entonces, hasta luego.",                                                    # 6
    "Tras despedirnos de todos, las dos hermanas desaparecen tras la puerta.",    # 7
    "O eso pensé yo...",                                                         # 8
    "¡Ah! ¡Casi se me olvida!",                                                  # 9
    "La puerta se abre de par en par y otra vez aparece Kurumi...",              # 10
    "¿Saben? ¡Kurumi se acordó de algo que tenía que decirles!",                # 11
    "???",                                                                      # 12
    "Saki-san... quería ver a Okkun.",                                           # 13
    "¿Okkun?",                                                                  # 14
    "¿Okkun?",                                                                  # 15
    "¿Okkun?",                                                                  # 16
    "¿Quién es Okkun?",                                                         # 17
    "Okuhiko-kun.",                                                             # 18
    "........¿Eh?",                                                              # 19
    "Por cierto, ¡Kurumi decidió llamarte “Onii-chan” a partir de ahora♪!",      # 20
    "¿Onii-chan?",                                                              # 21
    "¿Onii-chan?",                                                              # 22
    "¿Onii-chan?",                                                              # 23
    "¿¡Onii-chan!?",                                                             # 24
    "¿P-P-P-Por qué tengo que llamarme “Onii-chan” ante Kurumi!?",               # 25
    "Porque Kurumi no tiene hermano mayor.",                                     # 26
    "¿Y porque no tienes hermano mayor, ya decidiste llamarme “Onii-chan”?",     # 27
    "¡Sí!",                                                                     # 28
    "¡Una chica que no tiene hermano mayor puede llamar Onii-chan a alguien que parece hermano mayor!",  # 29
    "¿“Alguien que parece hermano mayor”? ... ¿Yo?",                             # 30
    "Sí. Para Kurumi, Onii-chan es la persona con más pinta de hermano mayor de todas. ¿Entendido?",  # 31
    "......Enti...endo.",                                                        # 32
    "Sin darme cuenta, estaba siguiendo su juego.",                             # 33
    "Es extraño, pero por algún motivo misterioso, cuando me llama una y otra vez “Onii-chan, Onii-chan”, de verdad me siento como un hermano mayor.",  # 34
    "¿Será esta la tal fuerza de la sugestión de la que he oído hablar?",        # 35
    "¡Bah, eso ya no importa!",                                                 # 36
    "En fin, ya lo sabes, Okkun.",                                               # 37
    "........¿Eh? ¿Qué cosa?",                                                    # 38
    "¡Lo de antes! ¡Que Saki-san quería verte, Okkun... eso es a lo que me refiero!",  # 39
    "¿Eh? ¿Saki-chan... me quiere... a mí!?",                                   # 40
    "Eso es... quiere a O-K-K-U-N♪",                                             # 41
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
