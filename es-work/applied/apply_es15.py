# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D1N_5.txt (54 bloques).
Ninguna linea EN lleva secuencias de control: ninguna ES debe llevarlas."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D1N_5.txt"

ES = [
    "...Después de eso, la conversación se animó un montón.",                   # 1
    "Los siete nos llevamos tan bien que parecíamos amigos de toda la vida.",    # 2
    "Al escuchar las anécdotas divertidas de todos, poco a poco dejé de preocuparme por mis premoniciones.",  # 3
    "...Bueno, ¿no será hora de que todos volvamos a casa?",                     # 4
    "Saki lo propone cuando la conversación llega a un punto muerto.",           # 5
    "Izumi-san, ¿no le estamos quitando su tiempo?",                            # 6
    "Pero esta tienda mañana cierra. ¡No se preocupen por mí, está bien!",       # 7
    "¿Eh? ¿De verdad?",                                                          # 8
    "Sí. Los martes es el día de descanso, así que...",                          # 9
    "...¡Ah! ¡En ese caso, se me ocurre una idea!",                             # 10
    "¿Qué tal si mañana vamos los siete a la piscina de antes?",                 # 11
    "Yo... quiero ir a la piscina.",                                             # 12
    "La primera en estar de acuerdo es Haruka. Hasta eso es raro de ver.",       # 13
    "Buena idea, Yuka.",                                                          # 14
    "Saki también parece animada.",                                              # 15
    "¿Y tú, Makoto?",                                                            # 16
    "A mí me da igual, así que sí.",                                             # 17
    "No tenía ninguna razón para oponerme.",                                     # 18
    "Es natural, pero si vamos a la piscina, todos se pondrán el traje de baño.",  # 19
    "Y esa es una oportunidad que ningún hombre se puede perder...",             # 20
    "¿Y tú, Okuhiko-kun?",                                                       # 21
    "Lo siento, pero voy a pasar. Tengo pensado bucear mañana.",                  # 22
    "¿Bucear?",                                                                  # 23
    "Sí. Parece que en el distrito comercial hay un sitio donde alquilan equipo de buceo...",  # 24
    "No puedes, Okuhiko-kun.",                                                   # 25
    "¿Eh? ¿Por qué? Si es por la licencia, la tengo, ¿eh?",                      # 26
    "No es eso. Es porque mañana las olas estarán altas.",                       # 27
    "¿Las olas?",                                                                # 28
    "Sí. Se acerca un ciclón tropical fuera de temporada desde el sur, así que mañana el oleaje estará fuerte.",  # 29
    "Me lo dijo Gen-san, el pescador, así que no hay duda.",                     # 30
    "Se quejaba de que por la tormenta no podía salir a pescar.",                # 31
    "Además, como este ciclón avanza despacio, así estará una semana más o menos.",  # 32
    "¿¡Qué!? ¿¡Seguro!?",                                                       # 33
    "Izumi-san asiente despacio.",                                               # 34
    "Maldita sea... ¡con tantas ganas que estaba...!",                           # 35
    "Bueno, eso ya da igual... Supongo que me uno con ustedes entonces.",       # 36
    "Okuhiko acepta a regañadientes.",                                           # 37
    "¿Y tú, Kurumi-chan?",                                                       # 38
    "Kurumi va a...",                                                            # 39
    "...?",                                                                      # 40
    "...",                                                                       # 41
    "¿Mm?",                                                                      # 42
    "...Kurumi también va a la piscina.",                                        # 43
    "Kurumi...",                                                                 # 44
    "Izumi-san mira fijamente a Kurumi.",                                        # 45
    "Por un instante, sus cejas se fruncen.",                                    # 46
    "¿Será solo cosa mía, o quiere decir algo...?",                              # 47
    "...En ese caso, yo también... ¿me dejarían ir con ustedes?",               # 48
    "¡Me alegro♪! Entonces quedamos, ¿verdad?",                                 # 49
    "Yuka está de un humor estupendo.",                                          # 50
    "Entonces mañana vengo a buscaros aquí...",                                  # 51
    "Por hoy, creo que lo dejamos aquí y volvemos a casa.",                      # 52
    "Vale. Entonces, tengan cuidado en el camino, ¿sí?",                          # 53
    "Nos despedimos de Kurumi e Izumi-san y salimos de Lunabeach...",            # 54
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
