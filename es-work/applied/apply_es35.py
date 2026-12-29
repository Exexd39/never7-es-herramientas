# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D3N_4.txt (57 bloques).
Ninguna linea EN lleva secuencias de control: ninguna ES debe llevarlas."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D3N_4.txt"

ES = [
    "Tras cambiarnos de ropa, todos nos encontramos en la puerta principal.",    # 1
    "Bueno, nos vamos, Kurumi-chan♪",                                            # 2
    "Con Kurumi despidiéndonos, empezamos a caminar hacia las aguas termales.",   # 3
    "Pero...",                                                                   # 4
    "¡Perdón, chicos!",                                                          # 5
    "...De pronto hablo yo.",                                                    # 6
    "Al final no voy a las aguas termales.",                                     # 7
    "¿Eh? ¿Por qué no?",                                                        # 8
    "La verdad es que me daba vergüenza, por eso no dije nada, pero...",         # 9
    "???",                                                                      # 10
    "...¡Yo también soy un fanático de “Oedo Gatten”!",                         # 11
    "¿Qué?",                                                                     # 12
    "¡Así que vuelvo al albergue! ¡Que empieza el programa enseguida...",        # 13
    "¡Nos vemos!",                                                               # 14
    "Me dirijo al albergue mientras siento a mis espaldas las miradas atónitas de los demás...",  # 15
    "Ah... Onii-chan... ¿Qué pasa?",                                             # 16
    "Nada, solo... también quería ver un rato la tele...",                       # 17
    "¿De verdad...?",                                                            # 18
    "Sí...",                                                                     # 19
    "Con cara de aburrimiento, Kurumi vuelve la mirada a la televisión.",        # 20
    "No puedo sacarme de la cabeza que no pretendiera quedarse aquí a ver “Oedo Gatten”.",  # 21
    "Entonces, ¿cuál es su razón para no querer ir a las aguas termales...?",     # 22
    "Pensándolo, me sobresalto al darme cuenta de algo.",                       # 23
    "Ahora que lo pienso, es igual que ayer, cuando Kurumi mintió con que le dolía la cabeza para no ir a la piscina...",  # 24
    "¿Será que otra vez se preocupa por su figura?",                             # 25
    "Ahora que lo pienso, ayer Kurumi también se quedó sola en Lunabeach cuando todos fuimos a la piscina, ¿no?",  # 26
    "Entonces dijo que le dolía la cabeza, pero...",                              # 27
    "¿Onii-chan?",                                                               # 28
    "De pronto, Kurumi me hace una pregunta.",                                   # 29
    "¿Quieres ir a ver un lugar interesante?",                                   # 30
    "¿Un lugar interesante?",                                                    # 31
    "Sí. Porque el “Oedo Gatten” de hoy está aburrido.",                          # 32
    "Kurumi coge el mando, apaga la televisión y se levanta de un salto.",       # 33
    "¿Y ese tal lugar interesante?",                                              # 34
    "Ya verás♪ ¡Sigue a Kurumi♪",                                                # 35
    "Kurumi sale corriendo por la puerta principal y se marcha con esas palabras.",  # 36
    "¡Oye, espera, Kurumi!",                                                     # 37
    "La perseguí al instante...",                                                # 38
    "Al salir al camino del bosque, Kurumi me toma de la mano.",                 # 39
    "Guiándome de la mano, avanza decidida a través de la oscuridad.",            # 40
    "La sensación y el calor de la mano de Kurumi se me metían en la palma.",    # 41
    "Su piel era tan suave como la de un bebé.",                                 # 42
    "Vale, ya basta. ¿No puedes decirme a dónde vamos?",                         # 43
    "Le pregunto esto.",                                                         # 44
    "Como dijo Kurumi, ¡a un lugar interesante!",                                # 45
    "Ya lo sé... Entonces cambio de pregunta. ¿Qué tiene de interesante ese lugar?",  # 46
    "Mmm... a ver...",                                                           # 47
    "Que te late el corazón, que te palpita fuerte, que te pones inquieto y que se te dispara la emoción... ¿ese tipo de sensación?",  # 48
    "Eso no tiene ningún sentido...",                                            # 49
    "¡Pero es que es algo que no se puede poner en palabras♪!",                   # 50
    "Ay... bueno, da igual...",                                                  # 51
    "Mejor me quedo callado y la sigo...",                                        # 52
    "Salimos a la carretera de la costa y caminamos un buen rato...",             # 53
    "...De pronto, Kurumi me mete en un matorral.",                              # 54
    "¡O-Oye, Kurumi!",                                                           # 55
    "Kurumi no me hace caso y solo avanza sin descanso hacia el fondo del matorral...",  # 56
    "Al poco tiempo...",                                                         # 57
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
