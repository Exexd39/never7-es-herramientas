# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D2A_2.txt (160 bloques).
Ninguna linea EN lleva secuencias de control: ninguna ES debe llevarlas."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D2A_2.txt"

ES = [
    "Las palabras de Haruka me dejan algo inquieto.",                            # 1
    "Los dolores de cabeza no son nada raro.",                                   # 2
    "De buena gana, probablemente habría pasado por alto la preocupación de Haruka.",  # 3
    "Sin embargo...",                                                            # 4
    "De pronto recuerdo la “campanilla” que encontré en la playa anoche.",       # 5
    "―¿Y si ese sueño era de verdad una premonición?",                          # 6
    "―¿Y si la chica de ese sueño era Kurumi?",                                  # 7
    "Sacudo violentamente la cabeza para alejar esos desagradables delirios.",    # 8
    "(Probablemente me estoy tomando demasiado en serio las cosas por los nervios.)",  # 9
    "(No fueron más que uno o dos pesadillas...)",                                # 10
    "Aun pensándolo así, no puedo evitar seguir preocupándome por Kurumi.",      # 11
    "Si voy a la piscina en este estado, no podré dejar de pensarlo y divertirme.",  # 12
    "¡Ya está, lo tengo!",                                                       # 13
    "Mi decisión ya está tomada.",                                              # 14
    "Vuelvo para echarle otro ojo a Kurumi.",                                    # 15
    "Haruka mira mis ojos en silencio.",                                         # 16
    "Y si parece estar bien, después me lanzo yo también a la piscina.",        # 17
    "Yo...",                                                                     # 18
    "Yo también voy contigo.",                                                   # 19
    "No, no hace falta. Ve tú con los demás a la piscina.",                      # 20
    "Si hacemos tanto ruido, a Kurumi tampoco le gustará.",                      # 21
    "...",                                                                       # 22
    "Haruka se queda un momento pensando en mis palabras en silencio...",       # 23
    "De acuerdo, entendido.",                                                    # 24
    "...Al rato responde y suelta quedamente mi muñeca.",                       # 25
    "Entonces yo me voy. ¿Le explicas esto a los demás?",                        # 26
    "...S-Sí.",                                                                  # 27
    "Le hago un gesto de tranquilidad a Haruka y empiezo a regresar por donde vine.",  # 28
    "A los pocos pasos, oigo la voz de Yuka desde lejos.",                      # 29
    "No alcanzo a distinguir lo que dice.",                                      # 30
    "Supongo que debería contestar...",                                          # 31
    "¡Vayan sin mí!",                                                            # 32
    "...Grito a todo pulmón, pero dudo que alguien pudiera oírme pese a mi volumen.",  # 33
    "El rugido ensordecedor del monstruo marino ahoga mi voz.",                 # 34
    "Regreso a Lunabeach.",                                                      # 35
    "Doy la vuelta desde Moon Beach hasta la entrada principal.",                # 36
    "Bueno, yo “pensaba” en hacer eso, pero justo cuando me acerco al local...",  # 37
    "La puerta se abre y alguien sale de dentro.",                               # 38
    "(¡Kurumi...!?)",                                                            # 39
    "Antes de que pueda llamarla, Kurumi sale disparada a la carretera asfaltada y gira al oeste.",  # 40
    "Casi como si huyera de alguien.",                                           # 41
    "Por supuesto, Kurumi no me nota, de pie junto a la pared de la tienda.",   # 42
    "Me quedo boquiabierto mirando a Kurumi correr.",                            # 43
    "(Kurumi... aunque dijo... que le dolía la cabeza...)",                     # 44
    "Ir a la piscina",                                                           # 45
    "Ir tras de Kurumi",                                                         # 46
    "Bueno, por la pinta que tiene, parece estar mejor, así que no hay de qué preocuparse.",  # 47
    "Lo mejor es que yo también vaya a la piscina.",                            # 48
    "Corro tras de los demás, que van muy por delante...",                       # 49
    "Corro tras de Kurumi sin dudarlo...",                                       # 50
    "La distancia entre Kurumi y yo es de unos cien metros.",                   # 51
    "Si grito, podría oírme.",                                                   # 52
    "Pero... no lo hago.",                                                       # 53
    "(Si puede correr así de rápido, es probable que mintiera sobre el dolor de cabeza...)",  # 54
    "(Entonces... ¿cuál era su verdadera razón para no querer ir a la piscina, que la llevó a mentir?)",  # 55
    "No lo sé, pero de momento no hay duda de que Kurumi guarda un secreto que no nos quiere contar.",  # 56
    "Si le hablo ahora mismo, no podré descubrir su secreto...",                 # 57
    "(Esto no me deja muy bien...)",                                             # 58
    "(No debería andar husmeando los secretos de los demás...)",                # 59
    "Aun pensándolo, no puedo reprimir mi curiosidad...",                       # 60
    "...Al rato, Kurumi baja el ritmo y empieza a caminar.",                    # 61
    "Por supuesto que está agotada; corría sin parar desde que salió de Lunabeach.",  # 62
    "Ni yo, que tengo más aguante, dejo de jadear...",                          # 63
    "Así mantengo fija la distancia con Kurumi y sigo siguiéndola de lejos.",     # 64
    "Me siento como un detective de campeonillo...",                             # 65
    "...Sin aviso alguno, Kurumi dobla a la izquierda hacia una calle lateral y desaparece.",  # 66
    "Para no perderla de vista, yo también salgo a esa calle a toda prisa...",   # 67
    "Hay una hilera de cerezos.",                                                # 68
    "(¿Quién iba a pensar que aquí florecían cerezos...)",                       # 69
    "Es una sorpresa agradable, pero ahora no es momento de contemplar cerezos.",  # 70
    "Por haber corrido hacia la calle, estoy demasiado cerca de Kurumi.",        # 71
    "Kurumi camina bajo uno de los árboles de más adelante.",                    # 72
    "De pronto, como si hubiera oído mis pasos, Kurumi se detiene y empieza a girarse.",  # 73
    "Antes de que se dé la vuelta, me escondo precipitadamente tras un árbol cercano...",  # 74
    "Con la espalda contra el tronco del árbol...",                              # 75
    "(¿De verdad debería hacer esto?)",                                          # 76
    "...Un rato de autoconversación.",                                          # 77
    "Pero ya he llegado hasta aquí. No hay vuelta atrás.",                      # 78
    "...???",                                                                   # 79
    "Bueno... no es que no pudiera dar media vuelta, pero quería descubrir el secreto de Kurumi a toda costa.",  # 80
    "Animado por mi nueva resolución, reanudo la persecución...",               # 81
    "Al pasar los cerezos, llego a un parque con una vista espectacular.",      # 82
    "En la entrada del parque hay un cartel escrito “Parque Mirador”.",          # 83
    "Ahora mismo, Kurumi apoya el codo en una de las barandillas del parque...",  # 84
    "...y contempla la inmensidad del mar.",                                     # 85
    "Por alguna razón, ver esa silueta solitaria me aprieta el corazón.",        # 86
    "Su juvenil flequillo ondea con la brisa marina...",                       # 87
    "En sus grandes ojos translúcidos se refleja el azul del mar.",              # 88
    "¿Qué podrá estar viendo Kurumi al otro lado del mar plateado?",            # 89
    "El cielo primaveral ante mí se extiende como abrazando felizmente al mundo...",  # 90
    "El interminable mar azul se pierde en el horizonte...",                    # 91
    "En medio de aquel paisaje majestuoso, Kurumi parece pequeña, frágil y efímera.",  # 92
    "Tendría ganas de correr a su espalda y abrazarla fuerte para quitarle toda esa tristeza.",  # 93
    "(¿Es este... el secreto... de Kurumi?)",                                    # 94
    "(¿Qué razón la llevó a mentirnos para venir hasta aquí?)",                  # 95
    "No podría haberle hablado.",                                                # 96
    "¿Será que vi algo que no debía ver?",                                       # 97
    "Que la chica, normalmente tan alegre, guardara en el fondo sentimientos que no puede decir a nadie...",  # 98
    "Ah...!",                                                                   # 99
    "¿Por qué...? Tú sí fuiste a la piscina, ¿verdad...?",                      # 100
    "Cuando me di cuenta, Kurumi se había dado la vuelta.",                    # 101
    "Me quedé tan atónito ante lo que vi que, sin darme cuenta, estaba parado justo detrás de ella.",  # 102
    "Se me olvidó por completo esconderme.",                                     # 103
    "N-No... estaba un poco preocupado, así que...",                            # 104
    "Me preocupé, así que volví a Lunabeach... pero como no estabas...",         # 105
    "Mentí, porque en esta situación no era momento de decir “la verdad es que te seguí a escondidas”.",  # 106
    "¿Así que viniste a buscarme?",                                              # 107
    "Sí...",                                                                     # 108
    "...",                                                                       # 109
    "...",                                                                       # 110
    "...",                                                                       # 111
    "...",                                                                       # 112
    "Un silencio incómodo flota en el aire...",                                  # 113
    "Sin embargo...",                                                            # 114
    "¡Vaya♪! ¡Ni tenías por qué preocuparte♪!",                                  # 115
    "...¿Eh?",                                                                   # 116
    "Porque eso era mentira♪",                                                   # 117
    "¿Mentira?",                                                                # 118
    "Kurumi mintió cuando dijo que le dolía la cabeza.",                        # 119
    "...",                                                                       # 120
    "La verdad es... que Kurumi estaba un poco avergonzada...",                 # 121
    "Pero esto es secreto, ¿eh?",                                                # 122
    "...Lo siento. No entiendo bien lo que dices...",                            # 123
    "...E-Eso... Kurumi no puede decirlo.",                                     # 124
    "???",                                                                      # 125
    "...¡Le daba vergüenza ponerse el traje de baño!",                          # 126
    "Porque... las de todos... las de todos... son grandes...",                 # 127
    "¿Grandes... qué quieres decir?",                                           # 128
    "Los pechos.",                                                               # 129
    "¿Los pechos?",                                                             # 130
    "Solo los de Kurumi son los de una niña, así que...",                       # 131
    "¿Por casualidad te preocupa tu figura?",                                   # 132
    "¡Ya basta! ¡No lo digas tan directo!",                                     # 133
    "¡Jajajajaja!",                                                              # 134
    "¡No te rías~!",                                                             # 135
    "No hay de qué preocuparse por eso, ¿verdad?",                              # 136
    "???",                                                                      # 137
    "Después de todo, no eres la única, ¿verdad? Yo creo que Haruka tampoco tiene, ¿qué dices?",  # 138
    "¡No digas que no tengo pechos~!",                                           # 139
    "¡Kurumi sí tiene pechos!",                                                 # 140
    "Oye, oye... eso no es lo que dijiste antes...",                             # 141
    "...",                                                                       # 142
    "...Bueno, en fin, creo que no es algo de lo que preocuparse.",             # 143
    "Si acabas de decir “no tengo pechos”...",                                  # 144
    "Pero en tu caso, aunque seas plana, como tienes las piernas largas, tu figura no tiene nada de malo, ¿verdad?",  # 145
    "Así que de verdad crees que Kurumi es plana...",                            # 146
    "Además, ¿qué hay del futuro? Tus pechos van a crecer...",                  # 147
    "¡En el futuro tus pechos seguro que van a crecer y crecer!",               # 148
    "¿Crees?",                                                                  # 149
    "Claro. ¡Así que no hay nada de que preocuparse!",                          # 150
    "Kurumi inclina la cabeza, como pensando en algo...",                       # 151
    "De acuerdo, entendido.",                                                    # 152
    "...Murmura esto.",                                                          # 153
    "Ya te lo dije antes, pero ¿podemos mantener esto en secreto de todos?",    # 154
    "Vale.",                                                                     # 155
    "Le sonrío mientras asiento hondamente.",                                    # 156
    "Entonces, ¿volvemos?",                                                      # 157
    "Empiezo a caminar y Kurumi viene trotando hasta mi lado.",                 # 158
    "Le echo un vistazo de reojo al rostro de Kurumi.",                         # 159
    "Toda huella de soledad en su expresión parece haberse desvanecido.",        # 160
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
