# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D3E_1.txt (78 bloques).
Ninguna linea EN lleva secuencias de control: ninguna ES debe llevarlas.
Bloques 22-24 y 54-56 son opciones / lineas intercaladas."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D3E_1.txt"

ES = [
    "―Y así, no paramos de pescar hasta entrada la tarde.",                    # 1
    "Solo hicimos una pausa para volver a Lunabeach a comer. No pescamos nada, porque Haruka devolvía todos los peces que sacaba.",  # 2
    "Con todo, la pesca resultó sorprendentemente divertida. Después seguimos con el sedal y así hasta ahora.",  # 3
    "Decido preguntarle por Saki.",                                              # 4
    "Lo de lo que pasó contigo y Saki...",                                       # 5
    "........",                                                                   # 6
    "Cuando dijiste que hablabais de pesca, eso... era mentira, ¿verdad?",      # 7
    "...Sí.",                                                                   # 8
    "¿Entonces de qué era? ¿Qué le dijiste a Saki?",                            # 9
    "...Si te lo digo, ¿me responderás con sinceridad?",                        # 10
    "P-Por supuesto...",                                                         # 11
    "¿De verdad?",                                                               # 12
    "...Sí, te lo prometo.",                                                     # 13
    "Haruka recoge las cañas y me mira.",                                       # 14
    "¿Alguna vez has besado a alguien?",                                        # 15
    "¿Eh?",                                                                     # 16
    "¿Qué es un beso?",                                                         # 17
    "Espera. ¿Esto era lo que le preguntabas a Saki?",                           # 18
    "Sí... le pregunté si había besado a alguien alguna vez.",                  # 19
    "¡Otra vez miente! Por cómo se comportaban las dos en ese momento, de ninguna manera hablaban de eso.",  # 20
    "Aun así, lo que salió de mi boca fue...",                                  # 21
    "Sí he.",                                                                   # 22
    "No he.",                                                                   # 23
    "Eh, a ver...",                                                             # 24
    "Yo... sí he.",                                                             # 25
    "¿Qué estoy diciendo?",                                                     # 26
    "Así la conversación se va cada vez más por las ramas.",                     # 27
    "¿Qué se siente al besar a alguien?",                                       # 28
    "Haruka me lo pregunta con la expresión inocente de una chica curiosa.",    # 29
    "E-Esto es malo. Todo va al ritmo de Haruka.",                               # 30
    "Si no cambio de tema enseguida...",                                         # 31
    "N-No he...",                                                               # 32
    "¿Qué estoy diciendo? ¿Qué clase de respuesta fue esa!?",                   # 33
    "Ya veo...",                                                                # 34
    "Haruka baja la cabeza, decepcionada. ¿Qué quería oír Haruka exactamente?",  # 35
    "Makoto... ¿alguna vez has querido besar a alguien?",                       # 36
    "¿Q-Qué? No sé cómo responder a eso...",                                   # 37
    "Bueno, eh, es que soy un chico... así que...",                             # 38
    "Cuando estoy con Haruka, acabó siempre poniéndome directo.",                # 39
    "¿Lo has hecho alguna vez?",                                                 # 40
    "Eso no se debe preguntar.",                                                 # 41
    "¿E... es así?",                                                            # 42
    "Sí...",                                                                    # 43
    "¿Entonces por qué la gente se besa?",                                       # 44
    "Mmm... Probablemente para dar forma al amor y confirmar los sentimientos mutuos.",  # 45
    "¿Confirmar...?",                                                            # 46
    "Es difícil de explicar con palabras...",                                   # 47
    "Entonces... bésame.",                                                       # 48
    "¿¡S-Sí!?",                                                                 # 49
    "Beso.",                                                                     # 50
    "El rostro de Haruka se acerca al mío. Aquella expresión empieza a abrumarme los sentidos.",  # 51
    "El corazón me sale disparado del pecho. Le echo una miradita de reojo al rostro de Haruka.",  # 52
    "N-No... no se puede besar por un motivo así...",                          # 53
    "Entonces, ¿quiere decir que no sientes ningún afecto por mí, Makoto...?",   # 54
    "No, no es eso...",                                                         # 55
    "¿C-Cómo debería responder a eso?",                                         # 56
    "No, no es eso...",                                                         # 57
    "........",                                                                   # 58
    "Vale, entendido. Entonces cierra los ojos.",                                # 59
    "No... e-ehm...",                                                           # 60
    "........",                                                                   # 61
    "Mientras dudo con la respuesta, el rostro de Haruka se ensombreció.",      # 62
    "P-Por favor, no me mires con esa cara triste...",                          # 63
    "Ya no pude aguantar más y decidí cumplir el deseo de Haruka.",             # 64
    "Vale, entendido. Entonces cierra los ojos.",                                # 65
    "Al oírme, Haruka cierra los ojos y yo la miro fijamente.",                  # 66
    "De los nervios, las mejillas de Haruka tiemblan como gelatina. Sus pequeños labios relucen seductores.",  # 67
    "Puse suavemente los labios en la frente de Haruka.",                       # 68
    "Fue solo un pico y duró apenas un instante.",                              # 69
    "Por algún motivo, me avergoncé y aparté los labios enseguida.",            # 70
    "Haruka abre de pronto los ojos y me mira. Y sigue mirándome.",             # 71
    "¿Esto es...?",                                                             # 72
    "Cuando le sostengo la mirada, Haruka se sonroja levemente. De pronto desvía la vista hacia el suelo.",  # 73
    "No sé qué siento. Es como felicidad... pero no logro explicarlo...",       # 74
    "―El sol se estaba poniendo. Decidimos dejar la pesca ahí y recoger.",      # 75
    "La mutua conciencia que nos teníamos hizo que el regreso al albergue fuera silencioso, sin decir una palabra.",  # 76
    "Al volver al albergue seguía incomodidad, así que nos retiramos cada uno a su cuarto.",  # 77
    "Menos mal que Yuka y los demás aún no habían vuelto.",                     # 78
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
