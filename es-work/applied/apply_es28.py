# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D2N_4.txt (64 bloques).
Ninguna linea EN lleva secuencias de control: ninguna ES debe llevarlas."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D2N_4.txt"

ES = [
    "De vuelta al albergue, me di un baño y, al salir, decidí invitar a Haruka a mi cuarto para preguntarle directamente por lo que pasó entre ella y Saki.",  # 1
    "Pensé que preguntarle de frente era lo mejor.",                            # 2
    "Si le cuento que la vi discutir con Saki en el espigón, podré resolverlo de una.",  # 3
    "¿De qué hablabas con Saki?",                                               # 4
    "........",                                                                  # 5
    "...Está bien si no quieres contármelo...",                                  # 6
    "Pensé que me enseñaría a pescar... pero no me enseñó.",                    # 7
    "No es eso.",                                                               # 8
    "Yo lo sabía claramente. Aun así, las palabras que salieron de mi boca fueron...",  # 9
    "Saki es una señorita mimada, después de todo.",                            # 10
    "Ese no es el problema...",                                                 # 11
    "Está bien... porque yo soy distinta...",                                   # 12
    "¿En qué sentido?",                                                         # 13
    "Porque no tengo... corazón...",                                            # 14
    "........",                                                                  # 15
    "No importa si no sé pescar...",                                            # 16
    "“Yo... te lo voy a enseñar.”",                                             # 17
    "“¿No tienes... corazón?”",                                                  # 18
    "Y-Yo te lo voy a enseñar.",                                               # 19
    "...¿De verdad?",                                                           # 20
    "Asentí.",                                                                  # 21
    "Pensándolo bien, hasta ahora nunca había intentado conocer a Haruka.",     # 22
    "Si quiere aprender a pescar, la acompañaré hasta el final.",              # 23
    "Lo primero es conocerla mejor y empezar a entender sus sentimientos.",    # 24
    "Quiero entender lo más profundo de los sentimientos de esta chica que dice no tener “corazón”. Después, ¿no podré preguntarle por Saki?",  # 25
    "Eso fue lo que pensé.",                                                    # 26
    "¿No tienes... corazón?",                                                   # 27
    "........No tengo ninguno.",                                                 # 28
    "No tener corazón... ¿qué quiere decir eso exactamente?",                  # 29
    "Haruka parecía cargar con algo que le era propio de ella.",                # 30
    "Haruka nunca nos ha abierto su corazón. ¿Será porque de verdad cree que no tiene? Bueno, en ese caso...",  # 31
    "Yo te lo voy a enseñar.",                                                  # 32
    "........¿Eh?",                                                              # 33
    "A pescar. Haruka, querías aprender a pescar, ¿verdad?",                    # 34
    "Haruka asiente con un gesto.",                                             # 35
    "¿De verdad me vas a enseñar?",                                             # 36
    "Esta vez fui yo quien asintió. Pensándolo bien, hasta ahora nunca había intentado conocer a Haruka.",  # 37
    "Si quiere aprender a pescar, la acompañaré hasta el final. Lo primero es conocerla mejor y empezar a entender sus sentimientos.",  # 38
    "Quiero entender lo más profundo de los sentimientos de esta chica que dice no tener “corazón”.",  # 39
    "Después, ¿no podré preguntarle por Saki? Eso fue lo que pensé.",           # 40
    "Mañana, los dos iremos a pescar.",                                         # 41
    "........",                                                                  # 42
    "¿Verdad? Es una promesa.",                                                 # 43
    "Una promesa...",                                                           # 44
    "Cierto, una promesa.",                                                     # 45
    "¿Cómo es posible hacer una promesa?",                                     # 46
    "¿Eh?",                                                                     # 47
    "No sabes lo que pasará mañana... ¿verdad?",                                # 48
    "Mañana iremos pase lo que pase. Eso es lo que decidimos los dos.",         # 49
    "¿Cómo puedes decidir eso?",                                                # 50
    "Eso es... porque confío en ti.",                                           # 51
    "Confiar...",                                                               # 52
    "Y tú también confías en mí.",                                              # 53
    "Yo también confío...",                                                     # 54
    "Cierto. Sin confianza mutua, una promesa no significa nada.",             # 55
    "Confianza mutua...",                                                       # 56
    "Sí...",                                                                    # 57
    "Entonces... ¿tú y yo... hemos logrado confiar la una en la otra?",         # 58
    "Cierto.",                                                                  # 59
    "Cuando llegue mañana, no olvides esta promesa. Cúmplea pase lo que pase. ¿De acuerdo?",  # 60
    "Haruka asintió despacio.",                                                 # 61
    "Parecía que quería decir algo, mordiéndose los labios.",                   # 62
    "Así, poco a poco, irá aprendiendo. Lenta pero seguramente, nacerá su “corazón”. Incluso Haruka debería poder darse cuenta de eso.",  # 63
    "Eso fue lo que pensé...",                                                  # 64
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
