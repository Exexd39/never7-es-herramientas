# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D2N_3.txt (119 bloques).
Ninguna linea EN lleva secuencias de control: ninguna ES debe llevarlas.
Bloques 11/12 y 74/75 son opciones de eleccion."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D2N_3.txt"

ES = [
    "Nos pusimos en camino hacia el albergue.",                                # 1
    "¡Oye, Ishihara!",                                                          # 2
    "¿Qué?",                                                                    # 3
    "Tú vienes conmigo, ¿verdad?",                                              # 4
    "¿Adónde?",                                                                 # 5
    "¡¿Cómo que adónde!?",                                                      # 6
    "A verla, tonto.",                                                          # 7
    "(¿Por qué yo? El invitado fuiste tú.)",                                    # 8
    "...Sin embargo, sería mentira decir que no me preocupaba Saki.",           # 9
    "Bueno, ¿qué hago yo...?",                                                  # 10
    "No ir.",                                                                   # 11
    "Ir.",                                                                      # 12
    "Eso no tiene nada que ver conmigo.",                                       # 13
    "Si vas, ve tú solo.",                                                       # 14
    "Qué frío eres.",                                                           # 15
    "Además, ¿no es Saki la que te tiene ganas?",                               # 16
    "Le sonrío con sorna mientras le palmoteo el hombro, burlándome de Okuhiko.",  # 17
    "Esas cosas no se me dan bien.",                                            # 18
    "Ya veo. Entonces mala suerte tuya.",                                       # 19
    "Me despido de Okuhiko con esas palabras sarcásticas y me alejo.",          # 20
    "Vaya, qué remedio.",                                                       # 21
    "Supongo que iré con él a la clínica.",                                     # 22
    "Además, tengo cierta curiosidad por lo que pasó entre ella y Haruka...",    # 23
    "Cuando nos disponemos a marcharnos, Kurumi nos sigue.",                   # 24
    "Okkun, Kurumi te va a dar una buena noticia.",                            # 25
    "¿Mmm? ¿Qué es, Kurumi-chan?",                                             # 26
    "Parece que Saki-san cree que el que la rescató del mar fue Okkun.",        # 27
    "¿Eh?",                                                                     # 28
    "Oye, oye, pero la que la rescató fue Izumi-san...",                         # 29
    "No importa, olvídate de ella.",                                            # 30
    "Pero si Izumi-san se entera, se va a enfadar.",                            # 31
    "¡Es que da igual lo de Onee-chan, ya te dije!",                            # 32
    "Está bien. No es culpa tuya que te dejara abandonado en la clínica, aunque tú no quisieras.",  # 33
    "¿Verdad, verdad? Mira, Okkun, sí me entiendes.",                           # 34
    "........",                                                                  # 35
    "Kurumi se da un par de palmaditas en la cabeza y vuelve otra vez a Lunabeach...",  # 36
    "El distrito comercial, cerrado, estaba frío y solitario, como un pueblo fantasma.",  # 37
    "Nunca habría imaginado caminar a solas con Okuhiko en toda mi vida...",    # 38
    "Dicho esto, es raro que Okuhiko me invitara.",                             # 39
    "Si se molesta en invitarme, un tío, es que trama algo.",                   # 40
    "Efectivamente, Okuhiko empezó a hablarme.",                                # 41
    "Ishihara. ¿Sabías que antes de que Saki-chan cayera al mar estaba discutiendo con Haruka-chan?",  # 42
    "Sí, no se parecía en nada a la Haruka de siempre...",                      # 43
    "Tú también quieres saber qué decía Haruka-chan, ¿verdad?",                 # 44
    "¿Le has preguntado a Haruka?",                                             # 45
    "Qué rígido eres. En esto lo importante es intuir, no preguntar de frente, ¿verdad?",  # 46
    "¿Qué? ¿Con “intuir” te refieres a que le vas a preguntar a Saki, verdad?",  # 47
    "Ni pensarlo. Desde luego no le voy a preguntar.",                           # 48
    "?",                                                                        # 49
    "Para eso estás tú, Ishihara.",                                              # 50
    "........",                                                                  # 51
    "Ya veo. Ese era su plan.",                                                 # 52
    "Como sospechaba, un egoísta de marca mayor.",                             # 53
    "Aun así, me guardé ese comentario para mí.",                                # 54
    "De todas formas, tenía pensado preguntárselo a Saki.",                     # 55
    "Kurumi tenía razón.",                                                      # 56
    "Saki estaba convencida de que Okuhiko le salvó la vida.",                  # 57
    "Y él ni siquiera lo niega. Al contrario, lo aprovecha.",                   # 58
    "Qué despreciable...",                                                      # 59
    "Oye, Ishihara, ¿verdad?",                                                  # 60
    "¿Y eso del “oye” qué? Se pone familiar como si fuéramos mejores amigos.",  # 61
    "Sin embargo, tras ignorarlo una y otra vez, por fin Okuhiko pegó un pisotón.",  # 62
    "(Está bien, está bien, por Dios...)",                                      # 63
    "Está claro que quiere que le pregunte por lo de Haruka.",                  # 64
    "Por cierto, ¿de qué hablabas con Haruka en ese momento?",                 # 65
    "........",                                                                  # 66
    "¿Eh? ¿En ese momento? ¿Haruka-chan? ¿De qué me hablas?",                  # 67
    "Ignoro con fastidio las palabras tan falsas de Okuhiko.",                  # 68
    "Justo antes de que llegara la ola, estabas hablando con Haruka, ¿no? Después corriste hacia el extremo del espigón...",  # 69
    "A-Ati... ¿le oíste algo a Haruka-chan?",                                   # 70
    "No, solo me entró la curiosidad.",                                         # 71
    "No fue nada...",                                                           # 72
    "Parece que Saki no tiene muchas ganas de responder...",                    # 73
    "Sacarle la verdad a toda costa.",                                          # 74
    "Si no quiere hablar, ya está.",                                            # 75
    "Desde luego no parecía que fuera nada. ¡Al fin y al cabo, casi empujas a Haruka!",  # 76
    "No hice nada de eso.",                                                     # 77
    "Sí lo hiciste.",                                                           # 78
    "No. ¡Maldita sea, no hice nada así!",                                      # 79
    "¿Entonces de qué hablabais?",                                              # 80
    "De nada... ¡de verdad que no hablamos de nada!",                           # 81
    "Mientes.",                                                                 # 82
    "¿Q-Qué pasa? ¿Por qué hablas así? ¿Tienes algo contra mí o qué?",         # 83
    "Nada de eso.",                                                             # 84
    "¿Entonces qué quieres!?",                                                  # 85
    "Solo quiero saber la verdad...",                                           # 86
    "Ishihara, deja eso. Ya ves que Saki-chan no quiere.",                      # 87
    "¡M-Maldita sea...",                                                       # 88
    "Marchaos. Es de lo más bajo atormentar a una mujer herida.",              # 89
    "Mujer herida... ¿pero Saki no tiene ninguna herida, no?",                  # 90
    "Le estás echando sal en la herida del corazón. ¿No lo entiendes siquiera?",  # 91
    "........",                                                                  # 92
    "...Si no quieres hablar, no tienes por qué hacerlo.",                      # 93
    "Entonces... da igual, ¿no...?",                                            # 94
    "........",                                                                  # 95
    "¿¡Qué! ¿¡Qué es eso!?",                                                    # 96
    "¿Por qué me miras así!? ¿Qué te he hecho yo?",                            # 97
    "No es que te esté reprochando... solo quiero saber la verdad.",            # 98
    "........",                                                                  # 99
    "En el espigón no estabas como de costumbre. Me preocupé...",                # 100
    "........",                                                                  # 101
    "Me preocupé. Por ti... y por Haruka.",                                     # 102
    "!!",                                                                      # 103
    "¿Saki...?",                                                                # 104
    "...Vete.",                                                                 # 105
    "¿Eh!?",                                                                    # 106
    "¡Vete! ¡Vete ya de aquí!!",                                                # 107
    "Saki... ¿qué pasa?",                                                       # 108
    "Marchaos. Saki-chan está molesta.",                                        # 109
    "O-Oye, Okuhiko...",                                                        # 110
    "...Esto... es idea tuya―",                                                 # 111
    "Por instinto, alzo la voz para defenderme.",                               # 112
    "En ese momento, mis ojos se posan en Saki.",                               # 113
    "Saki se aferra al brazo de Okuhiko, apoyándose en él y temblando, como confiando plenamente en él.",  # 114
    "Ahora mismo debo sonar ridículo. De ninguna manera puedo tener una conversación seria así.",  # 115
    "¡Vete!",                                                                   # 116
    "Fue la gota que colmó el vaso. Salí de la habitación sin decir una palabra.",  # 117
    "Me dejó un mal sabor de boca.",                                            # 118
    "Okuhiko... un día te lo cobraré...",                                       # 119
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
