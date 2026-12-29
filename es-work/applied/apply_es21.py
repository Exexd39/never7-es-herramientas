# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D2A_5.txt (59 bloques).
Ninguna linea EN lleva secuencias de control.
El habla tomada de Yuka (EN slurred) se traslada a espanol arrastrado."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D2A_5.txt"

ES = [
    "¡Gyajajajajajajajajá♪!",                                                    # 1
    "No sé qué tiene de gracioso, pero Yuka se ríe a carcajadas como las señoras de los programas de compras.",  # 2
    "Oye, ¿Yuka? Baja un poco el volumen. Kurumi puede estar durmiendo arriba.",  # 3
    "Señalando al techo, reprendo a Yuka.",                                      # 4
    "¡Oh! ¡Miiii perdoniii!",                                                   # 5
    "Yuka me golpea los hombros para disculparse.",                             # 6
    "(Maldita sea, es como un viejo...)",                                        # 7
    "Y entonces, allá...",                                                      # 8
    "¡Bueeeenoos diás!",                                                         # 9
    "Parece que el dolor de cabeza de Kurumi se le pasó por completo mientras no estábamos.",  # 10
    "En la taza de su mano derecha hay leche con una fina película encima, la típica bebida de los enfermos.",  # 11
    "Aun así, con lo bien que se ve Kurumi, no le pega nada ese asunto.",       # 12
    "Oh, Kurumi-tan... ¿Có-ó te te-sientes?",                                    # 13
    "¡Bien! Con una siestita se me pasó por completo.",                          # 14
    "¡Ohhhh! ¡Eso es bueno, eso es buuueno, najajajajá♪!",                       # 15
    "¡Ah!!",                                                                    # 16
    "Yuka, de pronto, se inclina hacia adelante y señala la taza de Kurumi.",   # 17
    "Y la señala con el índice y el corazón...",                                 # 18
    "¡Aca-ban de de-descubrir algo in-creí-ble!",                               # 19
    "...¿Eh?!",                                                                 # 20
    "¿Qué le pasa a Kurumi si la cru-zas con leche?",                           # 21
    "...¿Qué?",                                                                 # 22
    "¡Es un chiste, un chiste!",                                                # 23
    "¿Qué le pasa a Kurumi si la cru-zas con leche? ... ¡Kuruleche!",          # 24
    "...",                                                                       # 25
    "...",                                                                       # 26
    "¡Kyajajajajajajajá♪! ¡Bien hecho! ¡Bien hecho, Yuka-san!",                  # 27
    "¿S-De veras? Es que a mí me parece bastante forzado...",                   # 28
    "¡Ca-cállate, aguafiestas! ¡Gyajajajajajajajá♪!",                          # 29
    "Sin lugar a dudas, los dos están sumidos en su propio mundo.",            # 30
    "Me meto un dedo en la oreja y me quedo mirando sin motivo la lámpara del techo.",  # 31
    "Y entonces, cuando por fin termina la larga risotada...",                   # 32
    "Uaaaa...",                                                                 # 33
    "...Yuka suelta un gran suspiro y de pronto se hace cara de pena.",         # 34
    "¿Q-Qué pasa?",                                                             # 35
    "Ese giro de 180 grados me pone nervioso.",                                 # 36
    "To... To... To...",                                                        # 37
    "“To... To... To...”... ¡No me digas que es... “to-let”!",                   # 38
    "Ahora que lo pienso, el rostro de Yuka está bastante pálido, ¿no...?",     # 39
    "To... To... To...",                                                        # 40
    "Toro.",                                                                     # 41
    "¿Eh? ¿Toro? ¿Como la parte grasienta del atún?",                           # 42
    "Quiero comer toro...",                                                     # 43
    "¡Quie-e-ro co-meer to-o-ro!!",                                             # 44
    "¿P-Por qué tan de repente...?",                                            # 45
    "¡No importa! ¡Quiero toro! ¡Solo quiero comer to-oro!!!",                  # 46
    "Me rindo ante su abrumadora sinrazón.",                                    # 47
    "Entonces, ¿no es mejor que vayamos al distrito comercial a comprarlo?",    # 48
    "No. Eso no ba-basta. Necesito toro fresco y natura-al, ¡así que no pu-puedes con eso!",  # 49
    "Entonces, ¿y si vamos a pescar?",                                           # 50
    "Parece que Yuka no es la única diciendo tonterías...",                     # 51
    "¿Quieres ir a pescar toro, Yuka-san?",                                     # 52
    "Si quieres decirlo bien, es “¿vamos a pescar atún?”",                      # 53
    "Ah, cierto... Entonces, ¿vamos a pescar atún?",                            # 54
    "A ver, Kurumi, lástima, pero aquí no se puede pescar atún...",             # 55
    "¡Va-le! ¡I-mos a pe-es-car!",                                              # 56
    "¡Escucha lo que dicen los demás primero, Yuka!",                           # 57
    "To-dos, vamos a pescar atún, atún... ... Je, je♪",                         # 58
    "Ya no me salían palabras...",                                              # 59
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
