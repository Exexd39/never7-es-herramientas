# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D1N_2.txt (201 bloques).
Solo los bloques 141 y 144 replican codigos EN: %K%N."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D1N_2.txt"

ES = [
    "“Entonces, colémonos y echemos un vistazo!”",                              # 1
    "...La verdad, fui yo quien lo dijo, para romper el hielo.",               # 2
    "Casi todos están de acuerdo, pero hay una persona que sigue protestando tenazmente.",  # 3
    "Ahí está, ya lo viste, ¿verdad? ¡Volvamos ya!",                           # 4
    "La vacilación de Izumi-san es un poco sorprendente.",                      # 5
    "También me sorprendió que los demás estuvieran todos de acuerdo.",         # 6
    "Solo hice esa propuesta como broma.",                                     # 7
    "Aun así, que esto se vaya a hacer de verdad...",                           # 8
    "Parece que fue más fácil de lo que pensaba.",                              # 9
    "Dice Yuka.",                                                              # 10
    "Aunque habla en voz baja, se nota claramente que está emocionada.",       # 11
    "¿Eh? ¿No te lo dije?",                                                   # 12
    "Respondo con orgullo.",                                                    # 13
    "Esta piscina no tiene valla.",                                             # 14
    "En su lugar estaba rodeada de setos, así que al encontrar un hueco nos fue muy fácil colarnos.",  # 15
    "Y por suerte no había nadie más por aquí...",                              # 16
    "¡Ah! ¡Ya sé!",                                                            # 17
    "Yuka alza la voz, como si se le hubiera ocurrido algo.",                   # 18
    "???",                                                                    # 19
    "¡Voy a traer mi traje de baño!♪",                                        # 20
    "¿¡Q-Qué!?",                                                              # 21
    "Después de todo, logramos colarnos; sería una lástima no ir a nadar, ¿verdad?",  # 22
    "...",                                                                     # 23
    "Entonces, yo voy al albergue a por mi traje de baño... ¡avisa a los demás!",  # 24
    "¡Oye! ¡Yuka, espera!",                                                   # 25
    "Yuka se va de la piscina sin oírme...",                                   # 26
    "(“Voy al albergue”...)",                                                  # 27
    "Más fácil decirlo que hacerlo. Creo que de ida y vuelta se llevará cerca de una hora...",  # 28
    "¿Quiere que nos quedemos ahí hasta entonces?",                            # 29
    "Vaya... qué egoísta es a veces... la de Yuka...",                          # 30
    "...Mientras pienso eso, se acerca Saki.",                                 # 31
    "De pronto, empieza a hablarme.",                                           # 32
    "Al fin y al cabo, los hoteles japoneses son todos iguales...",             # 33
    "¿Eh?",                                                                    # 34
    "El dueño de este sitio no entiende la belleza de Moon Beach...",           # 35
    "La mirada de Saki es tan apasionada que da miedo.",                        # 36
    "Por mucho que se esfuercen los humanos, no pueden igualar la belleza de la naturaleza.",  # 37
    "“Tienes razón.”",                                                         # 38
    "“¿Crees eso?”",                                                           # 39
    "Tienes razón.",                                                            # 40
    "De momento, le doy la razón.",                                             # 41
    "¿Verdad...? Esto no es más que un vulgar centro de ocio. Me alegra que lo entiendas, Makoto-kun.",  # 42
    "Satisfecha, Saki me deja esas palabras y se aparta de mí.",                # 43
    "Sin embargo, la verdad es...",                                             # 44
    "¿Crees eso?",                                                             # 45
    "Por supuesto. Esto no es más que un centro de ocio de pésimo gusto.",     # 46
    "Saki me deja esas palabras y se aparta de mí.",                            # 47
    "No puedo simpatizar mucho con ella.",                                     # 48
    "Solo puedo pensar en lo romántico que es esto, algo totalmente fuera de mi carácter.",  # 49
    "Por romántico me refiero a la piscina... Las luces del fondo hacen que el agua parezca brillar.",  # 50
    "El haz de luces que se dispersa hacia el cielo desde el fondo de la piscina la hace parecer las puertas del Cielo.",  # 51
    "Las puntas de luz que atraviesan el agua son como un deslumbrante país de luz que se expande...",  # 52
    "Bueno, supongo que esto también está bien...",                            # 53
    "Okuhiko aparece de pronto y dice esto con un tono algo afectado.",        # 54
    "Gracias a eso, vuelvo de golpe a la realidad.",                            # 55
    "¿Eh? Ya entiendes lo que quería decir Kurumi, ¿verdad?",                  # 56
    "Ahora es Kurumi quien habla...",                                          # 57
    "Le respondo a su pregunta con una sonrisa.",                               # 58
    "―Espera, ¿y Haruka...?",                                                 # 59
    "Sin siquiera vagar con la mirada, encuentro a Haruka enseguida.",          # 60
    "Está sentada sola a la orilla de la piscina, con los pies dentro del agua.",  # 61
    "Cada vez que mueve sus piernas delgadas, crea pequeñas ondas que se expanden.",  # 62
    "La luz parpadeante se refleja y brilla sobre todo el cuerpo de Haruka.",  # 63
    "Camino lentamente hacia ella, como si me atrajera.",                      # 64
    "No digo nada y me siento en silencio a su lado.",                          # 65
    "Excepto por el chapoteo del agua, estamos envueltos en quietud.",          # 66
    "¡Vaya, venga, intenta atraparme!",                                        # 67
    "Un momento, Kurumi, no grites tanto.",                                    # 68
    "Al otro lado de la piscina, las dos felices hermanas se divierten juntas...",  # 69
    "De pronto, la suave brisa nocturna roza mi piel...",                       # 70
    "Está cargada del olor a primavera...",                                     # 71
    "Y Haruka... su figura casi transparente, bañada por la luz pálida, era hermosa.",  # 72
    "Pregúntale: “¿Te sienta bien?”",                                           # 73
    "No digas nada, solo mira el rostro de Haruka.",                            # 74
    "¿Te sienta bien?",                                                         # 75
    "Pregunto esto mientras miro sus puntas de los pies mojadas en el agua.",  # 76
    "...Sí.",                                                                  # 77
    "Con esa sola palabra, mi corazón se aprieta.",                              # 78
    "Hasta ahora, en su voz no había ni rastro de calidez.",                    # 79
    "Puede que sea la primera vez que siento algo así en Haruka.",              # 80
    "...No sé por qué, pero el pecho se me llena de emoción.",                 # 81
    "Cuando me doy cuenta de que estoy nervioso, desvío la mirada hacia la superficie del agua.",  # 82
    "No digo nada y solo miro el rostro de Haruka.",                            # 83
    "Parece no notar que estoy a su lado, y sigue mojando las puntas de los pies en el agua.",  # 84
    "Plas, plas...",                                                            # 85
    "Mientras contemplo su perfil, me doy cuenta de pronto de que hay algo diferente en su postura.",  # 86
    "¿Cómo decirlo con palabras...",                                           # 87
    "Como si se hubiera liberado de sus ataduras... como si hubiera alcanzado la iluminación...",  # 88
    "Esos ojos tristes... sus pupilas son como una ilusión en la que siento que me estoy hundiendo.",  # 89
    "...Se siente bien.",                                                       # 90
    "¿Eh?",                                                                    # 91
    "Me coge desprevenido su frase repentina.",                                # 92
    "No se me ocurre cómo responder. ...No, no es eso.",                        # 93
    "Sus palabras apretaron mi corazón.",                                       # 94
    "Hasta ahora, en sus palabras no había ni rastro de calidez.",              # 95
    "Puede que sea la primera vez que veo algo así en Haruka.",                 # 96
    "...No sé por qué, pero el pecho se me llena de emoción.",                 # 97
    "Cuando me doy cuenta de que estoy nervioso, desvío la mirada hacia la superficie del agua.",  # 98
    "Las luces centelleantes bailan ante mis ojos, desenfocándolos.",           # 99
    "La superficie ondulante me da mareos.",                                    # 100
    "El país de luz... parece que podría tragarme en cualquier momento...",     # 101
    "Mi campo de visión empieza a volverse borroso poco a poco...",            # 102
    "Una fatiga flotante envuelve mi cuerpo.",                                  # 103
    "Mi consciencia se vuelve difusa.",                                         # 104
    "(...¿Dónde... estoy...?)",                                                # 105
    "De pronto, recobro el sentido.",                                           # 106
    "Al otro lado de la piscina, Izumi-san y Kurumi siguen jugando la una con la otra.",  # 107
    "¡Oye! ¡Si no paras, me enojo!",                                           # 108
    "Je, je... ¡intenta atraparme!",                                           # 109
    "Kurumi está de pie muy cerca del borde de la piscina, provocando a Izumi-san.",  # 110
    "Izumi-san, intentando atrapar a Kurumi, empieza a acortar la distancia con pasos cuidadosos.",  # 111
    "Al rato...",                                                               # 112
    "¡Ahí te tengo!",                                                           # 113
    "...La mano de Izumi-san por fin agarra la manga de Kurumi.",              # 114
    "―Justo en ese instante!",                                                  # 115
    "De pronto, la tierra empieza a temblar.",                                   # 116
    "La tranquila superficie del agua se agita con oleajes que se forman con violencia.",  # 117
    "El haz de luz se hace añicos mientras se dispersa en todas direcciones.",  # 118
    "Cuando me doy cuenta, ya es tarde.",                                      # 119
    "Una gran cortina de agua salta al aire cuando Izumi-san cae a la piscina.",  # 120
    "Solo Kurumi queda en la orilla, como si hubiera sacrificado a Izumi-san para salvarse a sí misma (¿a esto se le llama “determinación”?).",  # 121
    "La cara de Izumi-san asomando sobre el agua tiene la expresión de un niño pequeño aterrorizado...",  # 122
    "De pronto, recobro el sentido.",                                           # 123
    "Al otro lado de la piscina, Izumi-san y Kurumi están jugando.",           # 124
    "(¿¡Qué!?)",                                                              # 125
    "¡Oye! ¡Si no paras, me enojo!",                                           # 126
    "Je, je... ¡intenta atraparme!",                                           # 127
    "Kurumi está de pie muy cerca del borde de la piscina, provocando a Izumi-san.",  # 128
    "(Está pasando otra vez...)",                                              # 129
    "Lo entiendo por intuición.",                                               # 130
    "(Está pasando lo mismo que antes...)",                                    # 131
    "(Lo mismo que cuando Haruka cayó en Moon Beach...)",                      # 132
    "Mientras pienso todo esto, Izumi-san empieza a acortar la distancia con Kurumi con pasos cuidadosos.",  # 133
    "De inmediato les grito.",                                                  # 134
    "¡No lo hagas, Izumi-san!",                                                 # 135
    "Izumi-san me echa una mirada de reojo.",                                   # 136
    "Sin embargo, al punto vuelve la vista a Kurumi sin detener la zancada.",  # 137
    "¡Izumi-san!",                                                             # 138
    "¡Kurumi!",                                                                # 139
    "Intento alzar aún más la voz, pero ninguna de las dos parece oírme.",     # 140
    "Así no llego a ninguna parte.%K%NTengo que darles una advertencia más clara. Entonces, yo...",  # 141
    "“Izumi-san, viene un terremoto!!”",                                        # 142
    "Corro hacia ellas.",                                                       # 143
    "Así no llego a ninguna parte.%K%NTengo que darles una advertencia más clara. Entonces, yo...",  # 144
    "¡Izumi-san, viene un terremoto!!",                                         # 145
    "...intento gritar.",                                                       # 146
    "Al oír mis palabras, Kurumi se gira hacia mí.",                            # 147
    "Pero aprovechando esa oportunidad...",                                     # 148
    "¡Ahí te tengo!",                                                           # 149
    "...Izumi-san por fin... agarra la manga de Kurumi.",                       # 150
    "Ya sé lo que va a pasar...",                                               # 151
    "La tierra tiembla, la piscina se agita y las luces salen volando en direcciones aleatorias.",  # 152
    "Para este momento ya es tarde...",                                         # 153
    "Una gran cortina de agua salta al aire cuando Izumi-san cae a la piscina.",  # 154
    "Su cara emerge de la piscina... con una expresión aterrada. No ha cambiado absolutamente nada respecto a lo que vi...",  # 155
    "...Al rato, la tierra se calma...",                                        # 156
    "...La superficie de la piscina vuelve a estar en calma.",                  # 157
    "Izumi-san ha salido de la piscina y está empapada de pies a cabeza.",     # 158
    "La completamente seca Kurumi y la empapada Izumi-san...",                  # 159
    "Las hermanas se miran la una a la otra...",                               # 160
    "...Y de pronto, empiezan a reír.",                                         # 161
    "Sus risas felices parecen un testimonio de su relación.",                  # 162
    "Las dos siguen riendo sin dar señales de parar...",                        # 163
    "(Ay... vaya, vaya...)",                                                   # 164
    "Suelto un suspiro y me dirijo al otro lado de la piscina.",               # 165
    "Si siguen así, su risa podría alcanzar al sol.",                            # 166
    "Sus dos voces rebotan en la pared del hotel, resonando cada vez más fuerte.",  # 167
    "Como resultado, poco después oímos a un guardia de seguridad gritar con fuerza de trueno...",  # 168
    "Corro hacia ellas.",                                                       # 169
    "Sé lo que va a pasar. Esto probablemente... En cualquier caso, ¡tengo que salvarlas!",  # 170
    "Izumi-san se acerca lentamente a Kurumi.",                                # 171
    "...¿Llegaré a tiempo?",                                                   # 172
    "¡Izumi-san, espera!!",                                                    # 173
    "Grito.",                                                                  # 174
    "Kurumi, ¡date por vencida!",                                              # 175
    "Pero Izumi-san no me oye.",                                                # 176
    "¡Kurumi, viene un terremoto! ¡Aléjate de la piscina ya!",                 # 177
    "Esta vez, grito hacia Kurumi.",                                           # 178
    "¿Eh? ¿Qué... dijiste?",                                                   # 179
    "La atención de Kurumi pasa de Izumi-san a mí.",                           # 180
    "...¡Pero, en ese instante!",                                              # 181
    "¡Ahí te tengo!",                                                           # 182
    "...Izumi-san por fin... agarra la manga de Kurumi.",                       # 183
    "Ya sé lo que va a pasar...",                                               # 184
    "La tierra tiembla, la piscina se agita y las luces salen volando en direcciones aleatorias.",  # 185
    "Para este momento ya es tarde...",                                         # 186
    "Una gran cortina de agua salta al aire cuando Izumi-san cae a la piscina.",  # 187
    "Su cara emerge de la piscina... con una expresión aterrada. No ha cambiado absolutamente nada respecto a lo que vi...",  # 188
    "...Al rato, la tierra se calma...",                                        # 189
    "...La superficie de la piscina vuelve a estar en calma.",                  # 190
    "(Ay... vaya, vaya...)",                                                   # 191
    "Suelto un suspiro y corro hasta donde cayó Izumi.",                        # 192
    "Izumi-san ha salido de la piscina y está empapada de pies a cabeza.",     # 193
    "La seca Kurumi y la empapada Izumi-san...",                               # 194
    "Las hermanas se miran la una a la otra...",                               # 195
    "...Y de pronto, empiezan a reír.",                                         # 196
    "Sus risas felices parecen un testimonio de su relación.",                  # 197
    "Las dos siguen riendo sin dar señales de parar...",                        # 198
    "Si siguen así, su risa podría alcanzar al sol.",                            # 199
    "Sus dos voces rebotan en la pared del hotel, resonando cada vez más fuerte.",  # 200
    "Como resultado, poco después oímos a un guardia de seguridad gritar con fuerza de trueno...",  # 201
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
