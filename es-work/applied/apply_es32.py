# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D3E_2.txt (269 bloques).
Solo los bloques 156, 210 y 221 replican secuencias de control de EN."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D3E_2.txt"

ES = [
    "Terminado de cambiarme, me tiré en la cama. El rostro de Haruka se formó vagamente en el techo.",  # 1
    "¿Qué siento yo por Haruka?",                                              # 2
    "¿De verdad solo pienso en ella como en una hija?",                        # 3
    "Aun así, nos besamos... No, fue solo en la frente.",                      # 4
    "¿Por qué no la besé en los labios en aquel momento?",                     # 5
    "En ese momento oí la voz de Okuhiko. Me incorporo en la cama, preguntándome qué pasaba.",  # 6
    "Suena furioso. Abro la ventana y veo a Okuhiko en la terraza.",            # 7
    "Tiene a alguien apoyado en la pared mientras le grita.",                   # 8
    "Algo me da mal presentimiento, así que salgo corriendo de mi cuarto.",     # 9
    "Salgo por la puerta principal y miro hacia la terraza.",                  # 10
    "Veo la espalda de Okuhiko. Le habla a... Haruka. Desde aquí se oye claramente su conversación.",  # 11
    "¿Por qué fuiste a pescar con Ishihara? ¿Qué le ves a ese tipo?",          # 12
    "Makoto... es amable conmigo...",                                           # 13
    "¿Amable? ¿Ishihara? Solo es un vulgar tipo. En cualquier caso, a leguas se le ve que tiene segundas intenciones.",  # 14
    "Nos tenemos confianza. Tú no lo entenderías...",                           # 15
    "El que no entiende de Ishihara eres tú.",                                  # 16
    "Lo que pasa entre Makoto y yo no te incumbe.",                             # 17
    "¡No es cierto! ¡Sí me incumbe! ¡Haruka-chan, yo...!",                      # 18
    "En eso, Haruka lo aparta de un empujón e intenta marcharse.",              # 19
    "Antes de que pueda, Okuhiko se gira y le agarra del brazo.",               # 20
    "En ese momento, por primera vez nuestros ojos se cruzan. Un rubor se extiende rápidamente por el rostro de Haruka.",  # 21
    "Okuhiko chasquea la lengua obscenamente y suelta el brazo de Haruka.",     # 22
    "Cuando entro en la terraza, Haruka viene hacia mí como lanzada.",          # 23
    "Vaya, qué forma tienes con las mujeres, el todopoderoso Okuhiko-kun.",     # 24
    "Cállate. Tú no tienes derecho a decir nada.",                              # 25
    "Vale. Haruka, ¿vamos?",                                                    # 26
    "Espera. Díselo tú de frente.",                                             # 27
    "¿Eh?",                                                                     # 28
    "Lo de ti y yo. De que nos tenemos confianza pase lo que pase... ¿verdad?",  # 29
    "Espera un mo-",                                                            # 30
    "Díselo a Okuhiko. Dile que no le incumbe. Dile que solo nosotros lo entendemos.",  # 31
    "Oye, ¿qué es todo esto?",                                                  # 32
    "¿Por qué no dices nada?",                                                  # 33
    "¿Está intentando confirmar mis sentimientos por ella?",                    # 34
    "¡Hasta hace un rato era ella la que decía que no lo entendía! En mi silencio, Haruka remata.",  # 35
    "¿Quieres decir que no nos tenemos confianza?",                             # 36
    "No es eso, no es eso...",                                                  # 37
    "Así que no piensas nada de mí... aunque me hayas dado un beso...",         # 38
    "........!?",                                                                # 39
    "¿Y... la besaste...? ¡Ishihara, maldito seas!",                             # 40
    "Escucha, Haruka. Lo de hace un rato no fue eso en absoluto.",              # 41
    "¿Qué... quieres decir?",                                                   # 42
    "No era sobre lo que siento por ti. Fue porque...",                          # 43
    "“Porque me pediste que te besara...”",                                      # 44
    "“Porque...”",                                                                # 45
    "Porque me pediste que te b-",                                               # 46
    "........¿Q-Qué diablos estoy diciendo?",                                     # 47
    "No entiendo por qué digo algo así.",                                        # 48
    "Por suerte, un puñetazo repentino de Okuhiko me interrumpe. Me acierta y caigo de rodillas.",  # 49
    "Miro rápidamente hacia Haruka; su rostro es tan inexpresivo de siempre, pero hay un dejo de tristeza en sus ojos.",  # 50
    "Probablemente oyó lo que dije.",                                            # 51
    "Porque...",                                                                 # 52
    "En ese instante, el puño de Okuhiko me acierta de lleno en la cara y caigo de rodillas.",  # 53
    "¡¿Cómo pudiste hacerle eso a Haruka-chan...!? ¡No te pertenece, maldita sea!",  # 54
    "Escupo y me levanto. Okuhiko ha agarrado a Haruka por los hombros.",        # 55
    "Haruka-chan, ¿qué le ves a este irresponsable?",                           # 56
    "........",                                                                   # 57
    "Yo soy distinto. Voy mucho más allá de la confianza. ¡Te quiero...!",       # 58
    "........",                                                                   # 59
    "¿No lo entiendes? ¡Mírame! ¡El hombre que te ama está aquí mismo!",         # 60
    "Haruka aparta la cabeza de Okuhiko y me mira a mí. Su expresión se oscurece.",  # 61
    "Yo... no entiendo... porque... no tengo corazón...",                        # 62
    "¡Haruka-chan...!",                                                          # 63
    "¡Basta, Okuhiko! ¡Haruka está empezando a encontrar su “corazón”!",         # 64
    "Aguárdate. Ni siquiera la amas.",                                           # 65
    "¿Tú... también andas detrás de un montón de chicas...? ¿Y Saki? ¿Por qué la buscas constantemente si ni siquiera la quieres?!",  # 66
    "Solo intentas aprovecharte de la buena voluntad de Haruka-chan.",           # 67
    "¡No me tomes el pelo! ¡Solo te molestó que Haruka se aferrara a su promesa conmigo! ¡Por eso te buscaste a Saki! ¿Qué te crees que es Saki?",  # 68
    "Saki... Saki no...",                                                        # 69
    "........!?",                                                                # 70
    "Se lo... lleva... siempre... por eso...",                                   # 71
    "No pasa nada, Haruka-chan. Saki-chan no tiene nada que ver con esto. Esa chica me da igual. ¡No me importa en absoluto...!",  # 72
    "Resuena un sonido seco.",                                                   # 73
    "Sobresaltados, giramos la cabeza hacia el sonido. Saki se queda congelada junto a la puerta principal, con la cesta en la mano.",  # 74
    "A sus pies hay raquetas de tenis desparramadas.",                          # 75
    "Yo... me voy... ya... Adiós.",                                             # 76
    "N-No es eso, Saki-chan. Hay una razón para...!",                            # 77
    "Saki empieza a huir y Okuhiko corre tras ella.",                            # 78
    "De un manotazo violento le aparta la mano estirada de Okuhiko. Yo me lanzo apresuradamente fuera de la puerta principal.",  # 79
    "En ese momento vuelven Yuka y Kurumi, riéndose de algo.",                   # 80
    "Saki azota la cesta contra la escalera. Después la pisa con saña.",          # 81
    "¡La pisa! Se oye cruji la madera. La cesta se hace pedazos. Vajilla de plástico por todas partes.",  # 82
    "¡Saki-san...!",                                                             # 83
    "¿Q-Qué pasó!?",                                                             # 84
    "Yuka y Kurumi se acercan corriendo, con las expresiones completamente cambiadas.",  # 85
    "Saki no se calma...",                                                       # 86
    "Mierda... ¿Qué hago?",                                                      # 87
    "Sujetarla a la fuerza.",                                                    # 88
    "Convencerla de que se calme.",                                              # 89
    "La sujeto con un nudo gordo. Aun así, sigue intentando pisotear cada pieza de vajilla una por una.",  # 90
    "¡Saki! ¡Cálmate!!",                                                         # 91
    "¡No me toques!",                                                            # 92
    "Saki me manda volando con una fuerza tremenda. Aturdido, retrocedo hasta la puerta principal.",  # 93
    "Saki nos mira a todos con reojo. Alarmados, Yuka y Kurumi se abrazan una a la otra.",  # 94
    "Okuhiko tiembla con lástima. En cuanto abro la boca, Saki estalla.",        # 95
    "¡No hables hasta que yo lo diga!",                                          # 96
    "¡Saki, cálmate! ¡Estar furiosa y armar la de Dios no sirve de nada!",       # 97
    "........",                                                                   # 98
    "Saki me mira a mí. En sus pupilas aún crepita la llama de la ira.",          # 99
    "........Madre mía... El rostro de Saki, hervido de ira, era de verdad aterrador.",  # 100
    "Es por sus sentimientos tan intensos hacia Okuhiko...",                     # 101
    "Es evidente que lo odia por el disgusto que le acaba de dar.",              # 102
    "Saki... san. Por favor... cálmate de momento.",                             # 103
    "Venga, a lo mejor todo esto es un enorme malentendido. Si lo hablamos entre todos, a lo mejor luego lo arreglamos y decimos “¡ah, era solo eso!”.",  # 104
    "...Hablar... entre todos.",                                                 # 105
    "Eso es, muy bien. Hagámoslo. ¿Verdad, Saki...?",                            # 106
    "Pongo una mano en el hombro de Saki... En ese instante, ella aparta mi mano con violencia.",  # 107
    "¡¡No me toques como si fuéramos amigos!!",                                  # 108
    "La expresión de Saki aún está más enfadada que antes. ¿Le eché más leña al fuego?",  # 109
    "Bah... ¿Hablar entre todos? ¿Y dónde coño haríamos eso? ¡Ya estoy harta de hacer de amiguitos con todos ustedes!!",  # 110
    "Intento abrir la boca para intentar arreglar la situación, pero Saki ni siquiera me lo permite.",  # 111
    "¡No hables hasta que yo lo diga!",                                          # 112
    "¡¿Qué dices, Saki!?",                                                       # 113
    "¡Cállate, Yuka! ¡Por qué no te pones a dibujar tus dibujitos como antes...!?",  # 114
    "........¡Saki!",                                                            # 115
    "........!?",                                                                # 116
    "Saki clava la mirada en Okuhiko, que encoge los hombros de un sobresalto.",  # 117
    "Kurumi corre hacia Saki y se le abraza.",                                   # 118
    "¡Saki-san, para! No... ¡A Kurumi no le gusta verte así...!",                # 119
    "¡No me toques!",                                                            # 120
    "Al instante siguiente, Saki empuja con fuerza a Kurumi.",                   # 121
    "¡Lanza a Kurumi contra las escaleras! Kurumi se queda sin aliento y mira a Saki aturdida.",  # 122
    "“¡Saki...! ¿Cómo pudiste...!?”",                                             # 123
    "Correr hacia Kurumi.",                                                      # 124
    "¡Saki...! ¿Cómo pudiste...!?",                                              # 125
    "........",                                                                   # 126
    "La expresión de Saki se deforma en sorpresa. Creo que al fin se da cuenta de lo que acaba de hacer.",  # 127
    "¡¡Kurumi!",                                                                  # 128
    "Corro hacia Kurumi. Saki se queda en la inmovilidad, aturdida.",             # 129
    "En ese momento, Haruka baja corriendo de la terraza y ayuda rápidamente a Kurumi a levantarse.",  # 130
    "Las manos delicadas de Haruka acarician la espalda de Kurumi con suavidad.",  # 131
    "¿Estás bien?",                                                               # 132
    "¡Hip! Kurumi rompe a sollozar con fuerza.",                                 # 133
    "Haruka clava una mirada dura en Saki.",                                     # 134
    "Se levanta. Se acerca y se acerca a Saki.",                                  # 135
    "Sin querer, contengo la respiración.",                                      # 136
    "No te acerques.",                                                           # 137
    "........",                                                                   # 138
    "¿Qué pasa? ¡Aléjate! ¡No tengo nada que ver contigo, maldito clon...!",      # 139
    "―¡!",                                                                       # 140
    "―¡!",                                                                       # 141
    "―Ah...",                                                                     # 142
    "―¿Eh?",                                                                      # 143
    "―¿C-Clon?",                                                                  # 144
    "En ese instante, el mundo pareció detenerse.",                               # 145
    "―Dice que Haruka es un clon.",                                              # 146
    "Una existencia creada usando parte de las células de alguien, fecundando un óvulo artificialmente.",  # 147
    "Una copia, por así decirlo.",                                               # 148
    "Copias...",                                                                  # 149
    "¿Que Haruka es un clon?",                                                   # 150
    "Recupero en la memoria los recuerdos de Haruka desde hace dos días.",       # 151
    "La Haruka que miraba gotear el agua del grifo.",                            # 152
    "La Haruka que mojaba los pies descalzos en las olas de la playa.",           # 153
    "El rostro de Haruka sudando mientras pedaleaba la bici.",                   # 154
    "La Haruka entusiasmada, que se olvidaba de sí misma por completo cuando pescaba conmigo.",  # 155
    "La Haruka que me pidió que la besara.%N―Esa cara. Esas mejillas sonrojadas.",  # 156
    "¿Que esa misma Haruka es un clon?",                                        # 157
    "Miro a Haruka, con la expresión inalterable, como si lo aceptara...",       # 158
    "Miro a Saki con ojos de incredulidad. Los demás también la miran.",          # 159
    "No miento. Lo sé. ¡Lo sé...!",                                              # 160
    "........No me lo puedo creer.",                                              # 161
    "¿Por qué no miras su cara? Tienes ahí escrito que lo admite.",              # 162
    "Urgh...",                                                                   # 163
    "........",                                                                   # 164
    "¿Lo entiendes, Okuhiko-kun? Esta es la verdadera naturaleza de esa chica a la que dices amar.",  # 165
    "Supongamos que Haruka-chan es un clon... ¿y qué? Los tiempos han cambiado. Todos saben que ahora hay uno o dos clones por cada mil niños de primaria.",  # 166
    "Además, hace nueve años se aprobó una ley que legaliza la fecundación de clones.",  # 167
    "Así es. Saki-chan, mejor no digas cosas tan casposas. Para nuestra generación eso es normal, no algo de lo que avergonzarse.",  # 168
    "Era cierto. La existencia de los clones es legal.",                          # 169
    "En el pasado, quienes creaban clones eran acusados de un grave pecado, y los propios clones también sufrían la persecución de los humanos...",  # 170
    "―Pero, ¿por qué?",                                                          # 171
    "La defensa de Okuhiko y Yuka sonaba un poco rara.",                          # 172
    "Sonaba vacía. Forzada.",                                                    # 173
    "Sonaba a que Haruka era el primer clon que realmente sabían que era un clon, así que improvisaron con los datos que tenían a mano para montar una supuesta “defensa”.",  # 174
    "Aunque... yo estoy igual. También es la primera persona que sé que es un clon.",  # 175
    "Saki, que temblaba de pies a cabeza, abre la boca y lo suelta a modo de regaño.",  # 176
    "Espléndido... ¡Qué espléndidos compañeros de seminario!",                   # 177
    "Ah, espera, Saki...!",                                                      # 178
    "Al ver salir corriendo a Saki, Yuka la persigue como lanzada. Por el camino hacia la casa de veraneo.",  # 179
    "―La figura de Yuka desapareció. Nosotros, los que quedamos, parecíamos el resto tras pasar la tormenta.",  # 180
    "Un aire incómodo flota en el ambiente.",                                    # 181
    "Aunque Okuhiko había dicho que los clones no eran raros en la sociedad, parecía bastante conmocionado.",  # 182
    "La chica que le gusta es un clon. Evidentemente todavía no es algo cercano, así que claro que le molesta.",  # 183
    "Kurumi seguía sollozando sin parar. Probablemente todavía no termina de entender lo que acaba de pasar.",  # 184
    "Recojo los pedazos de la cesta rota.",                                      # 185
    "De pronto siento que alguien me mira de reojo. Levanto la cabeza y veo a Haruka clavándome la vista.",  # 186
    "¿Es verdad... lo que dijo Saki? Haruka. Lo de hace un rato.",               # 187
    "Por eso no tengo corazón...",                                               # 188
    "Haruka...",                                                                 # 189
    "Porque soy el sustituto de alguien.",                                       # 190
    "........",                                                                   # 191
    "Porque no soy más que una copia.",                                          # 192
    "........Eso no-",                                                            # 193
    "¿Te sorprendiste?",                                                         # 194
    "No es verdad.",                                                             # 195
    "........",                                                                   # 196
    "¡No es verdad...!",                                                         # 197
    "Ya veo...",                                                                 # 198
    "Haruka aparta de pronto la vista de mí y abre despacio la puerta principal. Corro tras ella sin pensarlo.",  # 199
    "¡Haruka!",                                                                  # 200
    "........",                                                                   # 201
    "Eh... ¿cómo digo esto...",                                                  # 202
    "........",                                                                   # 203
    "“No te preocupes por eso.”",                                                 # 204
    "“La verdad... me sorprendí un poco.”",                                       # 205
    "........No te preocupes por eso. Que seas un clon o una copia, Haruka es Haruka. Aunque no tengas corazón.",  # 206
    "........",                                                                   # 207
    "........",                                                                   # 208
    "Haruka respira hondo, con gesto de sorpresa.",                               # 209
    "Después de eso, me quedo un poco a la deriva...%K%NDespués de eso...%K Después de eso, se me acabaron las palabras.",  # 210
    "........Me alegro.",                                                          # 211
    "¿Eh?",                                                                      # 212
    "Me alegra oírte eso, Makoto...",                                             # 213
    "........",                                                                   # 214
    "Se cierra la puerta; solo se oyen sus pasos alejarse...",                   # 215
    "Me quedé inmóvil en el sitio.",                                             # 216
    "Me preocupaba la expresión de Haruka de hace un rato. No parecía contenta en absoluto...",  # 217
    "La verdad... me sorprendí un poco.",                                         # 218
    "Aunque mis propias palabras me sorprenden, pensé que debía transmitir honestamente lo que sentía.",  # 219
    "Haruka espera mis siguientes palabras.",                                    # 220
    "Admito que no sé mucho de los clones.%K Como esto es algo nuevo para mí, por supuesto que me sorprende. Pero... pero, ya sabes...",  # 221
    "Eligo cuidadosamente las siguientes palabras.",                             # 222
    "Aunque seas un clon, Haruka es Haruka. Entre nosotros no ha cambiado nada.",  # 223
    "........",                                                                   # 224
    "........No cambiará nada.",                                                  # 225
    "Haruka respira hondo, con gesto de sorpresa.",                               # 226
    "........Me alegro.",                                                          # 227
    "¿Eh?",                                                                      # 228
    "Me alegra oírte eso, Makoto...",                                             # 229
    "........",                                                                   # 230
    "Se cierra la puerta; se alejan sus pasos...",                               # 231
    "Me quedé inmóvil en el sitio.",                                             # 232
    "Me preocupaba la expresión de Haruka de hace un rato. No parecía muy contenta...",  # 233
    "Fui a la casa de veraneo de Saki. El aire frío de última hora de la tarde me penetraba el cuerpo.",  # 234
    "―Tras entrar Haruka, calmé a Kurumi, que sollozaba, e intenté ir al cuarto de Haruka. La llamé muchas veces, pero no salió.",  # 235
    "¿Le habré dicho algo mal?",                                                 # 236
    "Después también me preocupó Saki, que había estallado de pronto en ira.",    # 237
    "Al fin y al cabo, ¿cómo sabía Saki que Haruka era un clon?",                # 238
    "Pensé en arrancarle esa respuesta.",                                         # 239
    "Justo cuando iba a abrir la puerta, Yuka sale desde dentro.",               # 240
    "¡Yuka! ¿Cómo está Saki?",                                                   # 241
    "Hasta que se calme, creo que no servirá de nada. Siempre ha sido así.",      # 242
    "¿En el pasado...? ¿Te refieres a cuando tú y Saki dibujabais juntas?",      # 243
    "¿Eh? Bueno, eso también... Más bien, ¿cómo está Haruka?",                   # 244
    "Todavía no ha salido de su cuarto.",                                        # 245
    "Ya veo...",                                                                 # 246
    "Pensé que ahora no podía hablar con Saki.",                                  # 247
    "Nos volvimos hacia el albergue.",                                           # 248
    "Oye, Yuka. ¿De verdad hay tanta diferencia entre los clones y los humanos?",  # 249
    "A ver... La única diferencia que veo es cómo nacen. Si son la copia de la información genética de alguien, entonces son como gemelos, ¿no?",  # 250
    "Pero Haruka dice que, al ser una copia, no tiene “corazón”...",              # 251
    "Nunca he oído que un clon normal diga algo así. Es imposible no tener “corazón”...",  # 252
    "Estoy de acuerdo. Es imposible que no tenga “corazón”.",                     # 253
    "Da la sensación de que es una idea delirante.",                             # 254
    "¿Una idea delirante?",                                                      # 255
    "¿Y si Haruka está convencida de que es algún tipo de ser especial?",        # 256
    "Un ser especial...",                                                        # 257
    "Sí. Tengo la sensación de que se aferra a esa idea delirante...",            # 258
    "........",                                                                   # 259
    "Al volver al albergue, vimos a Izumi-san acercarse a todo correr.",          # 260
    "En la mano llevaba una bolsa llena de comida.",                             # 261
    "¡Makoto-kun! ¡Yuka-chan!",                                                  # 262
    "¿Izumi-san? ¿Y la tienda?",                                                 # 263
    "Cerré antes. Aún así no iba a venir nadie. Ah, ¡lo siento por dejarte el encargo de Kurumi, sobre todo a ti, Makoto-kun!",  # 264
    "¿Eh? No, eh... Perdona, discúlpame.",                                        # 265
    "No me apetecía hablar con una Izumi-san de un humor tan inusual.",          # 266
    "Inclinando ligeramente la cabeza, me volví a mi cuarto. Izumi-san podrá pensar mal de mí, pero...",  # 267
    "¿Algo pasa?",                                                               # 268
    "Oí a Izumi-san preguntárselo a Yuka por mi espalda.",                       # 269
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
