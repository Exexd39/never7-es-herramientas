# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D1E_2.txt (486 bloques).
Los codigos de control se replican EXACTAMENTE igual que en la linea EN
(solo bloques 239 y 280 llevan %K)."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D1E_2.txt"

ES = [
    "Vaya, quién diría que aquí había una cafetería...",                        # 1
    "Yuka dice eso mientras vamos camino del distrito comercial, por un camino asfaltado junto a la costa.",  # 2
    "No lo había notado hasta que ella lo dijo, pero en efecto había una cafetería solitaria junto al camino.",  # 3
    "Es un edificio de dos plantas de madera, con un techo triangular azul y las paredes encaladas. El sol poniente las tiñe suavemente de tono rosado.",  # 4
    "Tiene buen gusto.",                                                        # 5
    "Dice Okuhiko.",                                                            # 6
    "Tiene razón... Al dar al agua y con el sonido agradable de las olas pequeñas en la orilla, recuerda a un restaurante italiano frente al mar Adriático.",  # 7
    "El letrero sobre la entrada dice “Lunabeach” en letras grandes.",          # 8
    "Lunabeach... ya veo.",                                                     # 9
    "En la puerta principal hay una placa con la palabra “ABIERTO”.",           # 10
    "Al rato dejamos de caminar para contemplar la cafetería tejiéndose con el cielo del atardecer.",  # 11
    "¿Eh? ¿Podrías ser...?",                                                   # 12
    "¿Eh?",                                                                    # 13
    "Busco de dónde viene esa voz. Me suena...",                               # 14
    "...Venía de detrás de la cafetería.",                                     # 15
    "Veo a una chica de pie ahí con una escoba en la mano. Nos mira fijamente.",  # 16
    "¿Eh? Esa chica es...",                                                    # 17
    "La chica apoya la escoba contra la pared y viene corriendo hacia nosotros.",  # 18
    "Eh... ¿ustedes son... los que pidieron la pizza de mariscos... verdad?",   # 19
    "Era la chica que nos trajo la pizza del mediodía.",                        # 20
    "¿Eh...? S-Sí, muchas gracias por eso...",                                 # 21
    "Cuando Okuhiko por fin la reconoce, una sonrisa torcida asoma lentamente en su rostro.",  # 22
    "Debe sentirse incómodo, después de haberse mentido sobre su identidad antes.",  # 23
    "Mmm... ¿qué es esto? ¿Ustedes la conocen?",                               # 24
    "Ah... ya veo. Yuka y Haruka no conocían a la chica en ese entonces.",     # 25
    "Ah... eh, ¿recuerdan la pizza que comimos al mediodía? Esta chica fue la que la trajo.",  # 26
    "Ah. Ya veo.",                                                              # 27
    "Yuka asiente un poco, entendiendo.",                                      # 28
    "Ehehe... ¡gracias de nuevo por su preferencia♪",                           # 29
    "La chica hace una pequeña reverencia.",                                   # 30
    "Ya veo, trabaja en esta tienda.",                                          # 31
    "...¿Eh? Ahora que lo pienso, Haruka está... ¿Eh? ¿Haruka?",               # 32
    "Haruka mira fijamente a la chica. Tiene la cara un poco pálida.",          # 33
    "...¿Haruka?",                                                             # 34
    "Al llamarla, la mirada de Haruka se vuelve hacia mí.",                     # 35
    "...¿Qué? Sus ojos me suplican algo, pero no sé qué.",                      # 36
    "Oye. Como estamos aquí parados charlando, ¿y si nos tomamos un descansito aquí?",  # 37
    "Yuka lanza su propuesta antes de que yo pueda hablar.",                    # 38
    "La atención de todos se vuelve hacia ella al instante.",                   # 39
    "Tienes razón, ando un poco cansado de tanto caminar. Sí, hagámoslo.",     # 40
    "Ah, sí, sí. Hagámoslo〜♪",                                                # 41
    "Así la idea de Yuka suma dos votos a favor.",                              # 42
    "¿Makoto? ¿Y tú?",                                                         # 43
    "¿Eh? ¿Yo? Ah, sí... no me importa.",                                     # 44
    "Estoy demasiado preocupado por Haruka ahora como para importarme mucho.",  # 45
    "¿Haruka? ¿A ti también te parece bien?",                                  # 46
    "Yuka le pregunta a Haruka al final. Por supuesto, da por hecho que aceptará...",  # 47
    "Yo... yo... paso... me voy a casa.",                                      # 48
    "¿Eh...? ¿Por qué?",                                                       # 49
    "Yuka se queda desconcertada ante esa respuesta inesperada.",              # 50
    "¿Eh? ¿Qué pasa, Haruka-chan? ¿No te sientes bien?",                       # 51
    "Haruka niega con la cabeza.",                                              # 52
    "Entonces, ¿por qué...?",                                                  # 53
    "...",                                                                     # 54
    "En ese caso, quédate. Si no tienes razón, no puedes irte por tu cuenta. Vamos, que es una actividad de grupo...",  # 55
    "...",                                                                     # 56
    "Haruka-chan también debe estar agotada. Seguro que te sientes mucho mejor si descansas un rato aquí.",  # 57
    "Sí, vamos, Haruka.",                                                       # 58
    "...De acuerdo.",                                                           # 59
    "Por fin Haruka asiente, pero parece a regañadientes.",                     # 60
    "Solo está cansada... puede que sea eso.",                                  # 61
    "Hizo lo mismo antes en el tenis, y también estaba sola en el albergue.",   # 62
    "La chica no tiene experiencia relacionándose con la gente, así que este campamento debe serle agotador...",  # 63
    "La forma en que Haruka mira a la chica de la entrega me molesta un poco, pero creo que probablemente es por el cansancio que mencioné.",  # 64
    "...Mmm. ¿Entonces todos están de acuerdo?",                               # 65
    "¿Eh? Sí, parece que sí.",                                                  # 66
    "La chica responde a mi respuesta con una sonrisa satisfecha.",             # 67
    "Entonces, ¡hora de hacerles de guía por Lunabeach a ustedes cuatro♪",      # 68
    "La chica nos guía a través de la entrada de Lunabeach.",                   # 69
    "¡Onee-chan, tenemos clientes〜♪",                                         # 70
    "...¿Eh? ¿Onee... chan?",                                                  # 71
    "¿Ah? ¿Kurumi haciendo de reclamo? Qué raro, ¿no?",                       # 72
    "La mujer tras el mostrador nos recibe con una sonrisa.",                  # 73
    "Parece tener principios de veinte.",                                       # 74
    "Su pelo corto y su delantal le sientan bien... Da la impresión de tener un aura bastante maternal.",  # 75
    "Eh... Dijiste “Onee-chan”, ¿quiere decir que ustedes dos son... hermanas?",  # 76
    "¡Sí! Onee-chan y Kurumi somos hermanas de sangre de verdad.",              # 77
    "La chica llamada Kurumi se echa hacia atrás el pecho y se ríe.",           # 78
    "...No sé si eso sea algo de lo que presumir...",                          # 79
    "...¿Eh?",                                                                # 80
    "...¿Haruka?",                                                             # 81
    "¿Será mi imaginación...?",                                                # 82
    "Me pareció ver a Haruka mirar a la mujer del mostrador con mucha agitación, pero...",  # 83
    "...",                                                                     # 84
    "Haruka mira en silencio el paisaje por la ventana.",                       # 85
    "Su cara no tiene expresión alguna.",                                      # 86
    "Es como una muñeca sin alma...",                                          # 87
    "...¿Así que en realidad fue solo mi imaginación?",                        # 88
    "E-Eh, entonces, si tu hermana es la dueña de esta tienda, ¿quiere decir que ustedes dos la tienen...?",  # 89
    "Ah... no es eso. Yo solo trabajo aquí a tiempo parcial, y Kurumi me ayuda.",  # 90
    "La mujer del mostrador responde a la pregunta de Yuka antes de que esta termine.",  # 91
    "¿Eh...?",                                                                # 92
    "Perdón, ¿dónde están mis modales? Soy “Izumi Morino”, empleada a tiempo parcial de esta tienda.",  # 93
    "Esta es Kurumi. Es mi hermana menor y a veces me ayuda en la tienda. Venga, Kurumi, saluda correctamente.",  # 94
    "La mujer llamada Izumi le pide a la chica que se presente.",               # 95
    "Ah... Eh... Soy “Kurumi Morino”. Ahora, como Kurumi tiene vacaciones escolares, vino aquí a divertirse con Onee-chan.",  # 96
    "Cuando la tienda está ocupada, Kurumi ayuda en varias cosas.",            # 97
    "Hoy vino un grupo de turistas a comer... Sin Kurumi habríamos tenido muchos problemas con ellos...",  # 98
    "Kurumi se da alabanzas a sí misma...",                                     # 99
    "¡Kurumi-chan, eres increíble♪",                                           # 100
    "Yuka acaricia la cabeza de Kurumi y le despeina el pelo.",                # 101
    "¡Sí! ¡Total que Kurumi ya es toda una adulta!",                           # 102
    "Lo dice, pero mientras disfruta de que le acaricien la cabeza se ve todo lo contrario.",  # 103
    "Demasiado mimo y el niño crece mimado. En fin, esa es mi opinión de persona ajena.",  # 104
    "(Izumi Morino-san y Kurumi Morino. Las hermanas Morino, eh...)",          # 105
    "(¿Eh? ... ¿Morino?)",                                                    # 106
    "El apellido “Morino” despierta algo en mí.",                              # 107
    "...¿Dónde lo había oído antes?",                                          # 108
    "¿Será solo mi imaginación...?",                                           # 109
    "Al rato, Izumi-san nos explica que el verdadero dueño de la tienda está ausente porque está en Italia comprando vajilla.",  # 110
    "Así que por ahora, Izumi se encarga de todo ella sola.",                  # 111
    "Al parecer, el dueño deja la tienda desatendida a menudo para viajes así.",  # 112
    "Digamos que en realidad soy la sustituta de la gerente.",                  # 113
    "Izumi-san lo dice con una sonrisa dulce.",                                # 114
    "Esa sonrisa amable y su encanto de mujer mayor hacen que mi corazón se acelere.",  # 115
    "Intento distraerme observando la tienda.",                                 # 116
    "El interior y el exterior parecen inspirados en un restaurante italiano.",  # 117
    "Los asientos del mostrador y las mesas, así como los adornos repartidos por ahí, combinan muy bien con la atmósfera del lugar.",  # 118
    "Contra la pared hay un viejo tocadiscos del que sale una vieja canción de jazz de hace décadas...",  # 119
    "...El interior de la tienda resulta bastante relajante.",                  # 120
    "Desde la ventana que da al mar se ve la costa de Moon Beach, dando al pequeño interior una sensación de profundidad y amplitud.",  # 121
    "En el fondo hay una puerta que parece dar a una terraza abierta al exterior.",  # 122
    "Sin embargo... solo de ver el mostrador, da la impresión de que el sitio podría confundirse fácilmente con un bar.",  # 123
    "De noche, esta tienda es a la vez restaurante y bar.",                     # 124
    "Izumi-san lo explica cuando me ve observar la distribución de la tienda.",  # 125
    "¡Ay! ¿Soy tan fácil de leer...?",                                         # 126
    "¿E-Eso es así...? Vaya...",                                               # 127
    "Asiento vagamente y desvío la mirada.",                                    # 128
    "Me temo que si miro a los ojos de Izumi-san ahora mismo, leerá mi mente...",  # 129
    "Esta vez decido ponerme frente a Kurumi.",                                 # 130
    "Por cierto... ¿Kurumi-chan, en qué curso estás ahora?",                   # 131
    "Cuando miro hacia allá, veo a Okuhiko hablándole a Kurumi.",              # 132
    "¿Eh? Mmm, tercero.",                                                       # 133
    "Ya veo, ya veo, ¿tercero de la secundaria? Pronto te tocarán los exámenes de ingreso a la prepa... estará difícil.",  # 134
    "¡No! ¡Kurumi no está en la secundaria, está en tercero de prepa!",         # 135
    "...",                                                                     # 136
    "...¿Eh?",                                                                 # 137
    "Se me tuerce la cara de la sorpresa. Okuhiko también se queda con la boca abierta.",  # 138
    "Por supuesto. Cuando trajo la pizza, los dos pensábamos que estaba en la secundaria.",  # 139
    "¡Kurumi tiene 17 años, después de todo!",                                 # 140
    "Se hincha las mejillas de protesta. ¿Tendrá algún complejo por su apariencia infantil?",  # 141
    "...Aunque... hay un límite para la cara de niño, ¿eh?",                    # 142
    "¿Y ustedes? Por lo que se ve, son universitarios, ¿verdad?",               # 143
    "Izumi-san nos pregunta esto mientras lo observa todo con una sonrisa.",     # 144
    "Es verdad. Nosotros también deberíamos presentarnos...",                   # 145
    "Yuka se aclara la garganta con una pequeña tos y acto seguido lo hace.",  # 146
    "Les dice que este año pasamos a tercero de la universidad.",              # 147
    "Que todos somos miembros del mismo seminario.",                           # 148
    "Que ahora nos alojamos en un albergue cercano por un “campamento de seminario”... Lo explica todo.",  # 149
    "Después, Yuka y yo nos presentamos.",                                      # 150
    "Yuka-chan y Makoto-kun, ¿eh...? Vale, lo recordaré.",                      # 151
    "¡Kurumi también lo recordará♪",                                           # 152
    "Y esta chica es...",                                                      # 153
    "...",                                                                     # 154
    "...?",                                                                    # 155
    "...??",                                                                   # 156
    "¡O-Oye! Haruka...",                                                       # 157
    "Haruka sigue mirando en silencio el paisaje de la ventana.",              # 158
    "Ah... E-Ehm... es Haruka Higuchi, otra miembro de nuestro grupo.",       # 159
    "Es un año menor que nosotros, pero se saltó un curso, así que está en el mismo grupo. ¿Verdad, Haruka?",  # 160
    "...",                                                                     # 161
    "...Bueno, parece que es muy tímida, sobre todo con desconocidos, y aunque no parezca muy sociable, por dentro es una chica muy buena.",  # 162
    "Yuka se esfuerza por apoyar a Haruka... Sin embargo, la propia chica no muestra ningún interés en seguirle el juego.",  # 163
    "Sí, tienes razón. Entiendo.",                                              # 164
    "Izumi-san sonríe, sin intimidarse ante el comportamiento de Haruka. No está claro si de verdad lo entiende...",  # 165
    "Así que eres Haruka-san. Encantada〜♪",                                   # 166
    "Kurumi extiende la mano, esperando un apretón de Haruka.",                 # 167
    "...",                                                                     # 168
    "Haruka le echa un vistazo a Kurumi, pero vuelve a mirar hacia la ventana.",  # 169
    "¡¿Haruka!?",                                                              # 170
    "A pesar de los ánimos de Yuka, Haruka no se mueve ni un milímetro.",       # 171
    "Kurumi retira incómoda la mano extendida y se rasca la cabeza.",          # 172
    "Pese a la grosería de Haruka, una sonrisa amable asoma en el rostro de Izumi-san al mirarla.",  # 173
    "El ambiente es bastante tenso...",                                         # 174
    "¡Y ahora, yo...!",                                                        # 175
    "Okuhiko llama la atención a gritos para intentar cortar el ambiente pesado.",  # 176
    "Su estallido repentino hace que todos, salvo Haruka, le pongamos atención.",  # 177
    "Solo porque se sienta olvidado no tiene por qué llamar la atención así...",  # 178
    "¡El siempre fresco buen mozo, el galante de corazón tierno, el guerrero de la justicia enviado por el propio Dios para proteger la Tierra... su nombre es “Okuhiko Iida”!!!",  # 179
    "Kurumi e Izumi-san inclinan la cabeza con confusión y miran a Okuhiko, que escupe todo eso de una vez.",  # 180
    "Estaba tan impaciente por hablar que soltó ese disparate de un tirón...",   # 181
    "Tras oír semejante presentación ridícula, Izumi-san se esfuerza por no reírse.",  # 182
    "Sin embargo, por alguna razón, las palabras de Okuhiko han dejado a Kurumi estupefacta.",  # 183
    "¿Dijiste... “Iida”?",                                                    # 184
    "Las palabras de Kurumi me dejan en shock.",                                # 185
    "Maldita sea, Okuhiko...! Cuando aceptaste la pizza te presentaste como “Asakura”...",  # 186
    "Okuhiko parece haberse dado cuenta también, y se queda tieso.",           # 187
    "Me quedo sin palabras de la impresión.",                                   # 188
    "¿Eh? Pero antes dijiste que era... “Asakura”.",                           # 189
    "Eh, no, yo, eh...",                                                       # 190
    "Okuhiko me mira. Yo giro la cabeza para ignorarlo. Fue su plan. ¿Por qué tendría que ayudarlo?",  # 191
    "En ese momento, la puerta se abre de golpe y con violencia.",              # 192
    "Todos nos giramos sorprendidos...",                                        # 193
    "Allí hay una chica con el pelo recogido en una coleta.",                  # 194
    "Soy “Asakura”. ¿Está la responsable?",                                    # 195
    "La chica nos mira a todos de arriba abajo. Aunque no es especialmente alta, siento que me mira por encima.",  # 196
    "Sí... esa sería yo...",                                                   # 197
    "Izumi-san responde con expresión ausente. Parece que esta chica de aspecto adinerado no le impone nada. Es toda una mujer.",  # 198
    "¿¡Qué significa esto!?",                                                   # 199
    "Grita de pronto. Todos nos quedamos paralizados.",                         # 200
    "Quizá se haya dado cuenta de lo inquietos que estamos, porque la chica respira hondo.",  # 201
    "Parece que se ha calmado un poco.",                                        # 202
    "Disculpe. Me llamo Saki Asakura. Soy de la residencia de veraneo de los Asakura.",  # 203
    "Se llama Saki. Una casa de veraneo, eh... No solo parece adinerada; lo es.",  # 204
    "Ya veo... Gracias por su continuada preferencia...",                        # 205
    "No es que use este lugar siempre... ¿Dónde está la pizza que pedí?",       # 206
    "¿Eh? ¿De qué habla?",                                                    # 207
    "¡Mi P-I-Z-Z-A! ¿Cuántas horas cree que llevo esperándola!?",              # 208
    "¿Cuántas?",                                                              # 209
    "¡Seis horas, seis malditas horas! ¿¡Qué tipo de tienda tiene usted aquí!?",  # 210
    "¿Esperaste tanto?",                                                       # 211
    "Parece que hay gente con bastante tiempo libre.",                          # 212
    "No les estaba hablando a ustedes dos.",                                    # 213
    "Yo tampoco tenía intención de hablar con usted.",                          # 214
    "Yo solo decía lo que pensaba.",                                            # 215
    "¡No hablen hasta que yo lo diga! ¿Entendido!?",                           # 216
    "¿Eh?",                                                                    # 217
    "Saki me lanza una mirada desagradable.",                                  # 218
    "Ante esa mirada desafiante, yo...",                                        # 219
    "Me quedo callado.",                                                       # 220
    "Le contesto de inmediato.",                                                # 221
    "Simplemente me quedo callado.",                                            # 222
    "Decido contestarle sin pensarlo dos veces.",                               # 223
    "¿Y tanto por qué...?",                                                    # 224
    "¿¡Qué fue eso...!?",                                                     # 225
    "Solo digo. Siento lo de tu pizza, pero si estabas tan enojada, mejor habrías llamado antes.",  # 226
    "Un argumento completamente razonable.",                                    # 227
    "Saki vacila, pero solo un instante. Al poco, se enoja aún más.",           # 228
    "Vaya... No saben nada... ¡Por eso no quiero hablar con gente tan vulgar!",  # 229
    "¡Basta! Ya lo dije antes, ¡pero no tengo ánimo de discutir con ustedes!! ¡Lo que me interesa ahora es solo la responsable!",  # 230
    "Lo que diga probablemente sea inútil... Hora de poner fin a esta discusión sin sentido.",  # 231
    "Sí, sí. Te entiendo. Pero ya sabes...",                                    # 232
    "...?",                                                                    # 233
    "No deberías ser tan grosera, gritándole así a desconocidos.",             # 234
    "...",                                                                     # 235
    "Ja. Ahí está. No me someto a ninguna presión de la alta clase.",          # 236
    "Además, ese era mi sentimiento sincero. Si se callara, incluso parecería una joven refinada.",  # 237
    "¡Fhm...!",                                                                # 238
    "No sé si haya recuperado la calma, pero parece haber decidido que discutir más no sirve de nada.%KMe lanza una última mirada furiosa antes de dirigirse al mostrador.",  # 239
    "De reojo, Yuka contiene la respiración y se queda mirando a Saki.",       # 240
    "Parece sorprendida.",                                                      # 241
    "Oigo a Okuhiko resoplar, como diciendo “Fhm”.",                            # 242
    "A Saki no le han gustado mis palabras.",                                  # 243
    "Naturalmente, Haruka ha estado mirando al suelo todo este rato.",         # 244
    "¿Qué está pasando, en serio?",                                            # 245
    "Saki se apoya enseguida en el mostrador con el cuerpo.",                  # 246
    "Parece que va a seguir regañando a Izumi-san.",                            # 247
    "Y, ¿qué hiciste durante esas seis horas?",                                # 248
    "¡Esperé, por supuesto!",                                                  # 249
    "¿Seis horas seguidas?",                                                   # 250
    "¡Ni hablar! ¡Yo tampoco tengo ese tipo de tiempo!",                       # 251
    "Izumi-san intenta ser amable, pero su tono es... ¿cómo decirlo...? desganado.",  # 252
    "En cualquier caso, sus palabras solo parecen avivar la irritación de Saki.",  # 253
    "Yo... eh... eh... eso le dije. Sí. Le dije que se conformara con lo que había.",  # 254
    "Pero sabía perfectamente que había pedido una pizza, aunque no entienda lo que digo.",  # 255
    "Sí, sí.",                                                                 # 256
    "Oye, ¿de qué habla?",                                                     # 257
    "Sin embargo, Izumi-san solo asiente con todo lo que dice...",            # 258
    "¡Así que no me quedó más remedio que entretenerme esperando!",            # 259
    "Ya veo.",                                                                # 260
    "No entiendo nada. ¿De verdad lo entiende Izumi-san?",                    # 261
    "En ese momento, Kurumi se acerca a su hermana.",                           # 262
    "¿Onee-chan, entiendes lo que dice?",                                      # 263
    "Sí, eso mismo quiero preguntarle yo también.",                            # 264
    "Izumi-san le susurra algo a Kurumi.",                                      # 265
    "No pasa nada, no pasa nada. En casos así, solo hay que hacer “aquello”.",  # 266
    "¿Eh? ¿A qué te refieres?",                                                # 267
    "No se puede evitar, así que mejor dejemos que se desahogue por ahora.",   # 268
    "A este tipo de personas solo les da por hablar, y luego se van a casa. Hasta entonces, solo hay que aguantar... ¿De acuerdo?",  # 269
    "Ya veo. Es una manera bastante impresionante de manejarlo.",              # 270
    "¿Pero por qué tenemos que aguantar?",                                     # 271
    "Porque hubo un error en la entrega, así que...",                          # 272
    "¿¡Qué!? ¡Kurumi sí lo entregó!",                                          # 273
    "No grites. Si no hubo error de tu parte, ¿entonces cómo terminó todo así?",  # 274
    "¡Qué cruel! ¡Onee-chan, desconfías de Kurumi!",                           # 275
    "Pero ella dice que nunca llegó.",                                          # 276
    "¡Sí llegó! ¡Kurumi se lo entregó a “Asakura-san”!",                       # 277
    "De pronto me doy cuenta de lo que pasa. Era la pizza del mediodía.",      # 278
    "Kurumi había dicho que se la llevaba a un “Asakura-san”.",                # 279
    "Y entonces, Okuhiko...%KMiro a Okuhiko.%KEl tipo está inquieto; seguro que también entiende lo que pasa.",  # 280
    "En ese momento, Saki golpea el mostrador.",                               # 281
    "¡No hablen hasta que yo lo diga!",                                        # 282
    "¡Kurumi sí se lo entregó a “Asakura-san”!",                               # 283
    "Señala a Okuhiko. Okuhiko gira la cabeza al instante, como diciendo “¡Ay, caramba!”.",  # 284
    "¿¡Qué significa eso, en concreto!?",                                      # 285
    "Saki mira fijamente a Okuhiko. Okuhiko se detiene en seco. Parece que intentaba escapar.",  # 286
    "“No, verás, es que...”",                                                  # 287
    "No voy a cubrir a Okuhiko.",                                              # 288
    "Decido defender a Okuhiko.",                                               # 289
    "No, verás, es que...",                                                    # 290
    "“No hables hasta que yo lo diga”, ¿recuerdas!? ¡Ahora solo me interesa ese hombre de allá!",  # 291
    "Saki me rechaza en frío. ...No sirve, no puedo intervenir.",              # 292
    "Me apena por Okuhiko, pero no puedo hacer nada.",                         # 293
    "No pienso cubrir a Okuhiko.",                                             # 294
    "Él fue quien causó todo este lío.",                                        # 295
    "...No, quizá todo empezó con la cocina de Yuka...",                       # 296
    "Saki se cierra sobre Okuhiko de inmediato cuando, de pronto, Yuka habla.",  # 297
    "Saki... ¿puede que seas esa Saki Asakura?",                               # 298
    "...?",                                                                    # 299
    "Recuerda, éramos amigas en la secundaria...",                             # 300
    "Eh, ¿cómo comprobarlo...? ¡Ah, ya! ¿No recuerdas? Dibujamos juntas la del mago en aquel evento.",  # 301
    "...¿¡Yuka!?",                                                             # 302
    "¡Sí eres tú! Cuánto tiempo. ¿Cuántos años han pasado?",                   # 303
    "No te veo desde que entré en la sección pregrado de la Universidad K... 5 años.",  # 304
    "Qué nostalgia. ¿Cómo estás? ¿De verdad entraste a la Universidad K?",     # 305
    "Por supuesto. Pero Yuka, ¿qué haces en esta isla? No vives aquí, ¿verdad?",  # 306
    "¡De ninguna manera! Estoy aquí por el “campamento de seminario” de la universidad. Me alojo en el albergue al final de la carretera de la colina, rodeada de bosque...",  # 307
    "¿Eh? Entonces, ¿no significa que están cerca de mi casa de veraneo?",      # 308
    "Las dos se han puesto de repente eufóricas.",                              # 309
    "Según Saki, parece que viene aquí cada año a quedarse en su casa de veraneo.",  # 310
    "Dice que está aquí desde las vacaciones de exámenes de febrero.",          # 311
    "Parece que se relaja aquí hasta que empiece su próximo semestre.",        # 312
    "Hay una gran diferencia entre nosotros.",                                 # 313
    "Mientras pienso eso, Izumi-san se interpone entre Yuka y Saki.",          # 314
    "Entonces, esta noche les invito a cenar. ¡Será para celebrar su reencuentro♪",  # 315
    "¿Eh? No... es demasiado.",                                                # 316
    "E-Esperen un momento... Vine a aclarar lo de mi pizza...",                # 317
    "Entonces, considérenlo también como una disculpa...",                     # 318
    "Izumi-san echa un vistazo de reojo a la atónita Saki y luego mira hacia nosotros.",  # 319
    "¿Ustedes también comen con ellas?",                                       # 320
    "¿Ustedes también comen con ellas?",                                       # 321
    "“Con mucho gusto♪”",                                                      # 322
    "“Ehm...”",                                                                # 323
    "¡Con mucho gusto♪",                                                      # 324
    "Respondo sin dudarlo.",                                                    # 325
    "Sorprendida, Haruka levanta la cara como si fuera a decir algo.",         # 326
    "Sin embargo, vuelve a callarse y recupera su rostro inexpresivo.",         # 327
    "¿Te parece bien?",                                                         # 328
    "Ehm...",                                                                  # 329
    "No sé qué responder.",                                                    # 330
    "Me incomoda que gente a la que acabamos de conocer haga tanto por nosotros.",  # 331
    "Por otro lado, si volvemos al albergue, lo único que nos espera es la cocina letal de Yuka.",  # 332
    "¿Qué hago...?",                                                           # 333
    "Miro a la vacilante Haruka.",                                              # 334
    "...Haruka desvía de pronto la mirada.",                                   # 335
    "...“Yo paso”... es lo que parece querer decir.",                           # 336
    "“En ese caso, entonces...” Justo cuando empiezo a pensar eso...",          # 337
    "Oye, vente a comer.",                                                      # 338
    "Kurumi interrumpe mis pensamientos mientras me agarra el brazo con ambas manos y tira de él. Parece un niño pidiendo un juguete.",  # 339
    "Aunque acabamos de conocernos, será triste que se vayan ahora. Está bien, ¿verdad?",  # 340
    "Así es. No hace falta que se coarten...",                                  # 341
    "Izumi-san se monta en el rollo de Kurumi.",                               # 342
    "Es que...",                                                               # 343
    "Aun así, me preocupa el comportamiento de Haruka de antes.",               # 344
    "¿O será...",                                                              # 345
    "??",                                                                     # 346
    "¿Acaso... no quieren comer lo que yo preparé?",                            # 347
    "Izumi-san sigue sonriendo al decir esto. Sin embargo, sus ojos inquietos la delatan.",  # 348
    "...No, nos encantaría que nos invite.",                                   # 349
    "...No había manera de rechazarla.",                                        # 350
    "Entonces, ¿les parece bien?",                                              # 351
    "Era un poco rollo volver al albergue a preparar todo, así que me alegro.",  # 352
    "Oye, ¿a ti también te parece bien, Saki? De todas formas volvemos a casa juntos.",  # 353
    "Mmm...",                                                                  # 354
    "...Es verdad. Bueno, me has convencido...",                               # 355
    "¡Vale, entonces quedamos♪",                                               # 356
    "Por cierto, Izumi-san... ¿Qué hay para comer aquí...?",                   # 357
    "Mmm, a ver...",                                                           # 358
    "Su rostro vacila un instante, pero recupera al punto su brillo.",         # 359
    "¡Hay paella y ensalada italiana, y también sopa de calabaza!",           # 360
    "No se puede hacer paella.",                                                # 361
    "Se me escapa sin darme cuenta.",                                          # 362
    "¿Imposible...?",                                                         # 363
    "Ah, ¿puede que... desconfíes de mis habilidades?",                        # 364
    "¿Eh? Ni hablar, jamás pensaría eso.",                                     # 365
    "Entonces, ¿por qué es imposible?",                                        # 366
    "Porque se te acabó el arroz, ¿verdad?",                                   # 367
    "¿Eh?",                                                                    # 368
    "Sorprendida, Izumi-san revisa el tarro de arroz en el rincón del mostrador.",  # 369
    "E-Es verdad... solo quedan como cinco onzas de arroz...",                 # 370
    "¡O-Onee-chan! ¡Fue el grupo de mediodía!",                                # 371
    "Kurumi grita esto de pronto.",                                             # 372
    "Ah, ya veo. Dicho esto, tienes razón...",                                 # 373
    "Se me había olvidado por completo, pero... Hoy temprano vino un grupo de diez que comió curry...",  # 374
    "¿Eh??? ...Pero Makoto-kun, ¿cómo sabes eso?",                            # 375
    "Es que...",                                                               # 376
    "¿Eh...?",                                                                # 377
    "Es que... ¿qué?",                                                        # 378
    "¿Qué estoy diciendo?",                                                    # 379
    "Ahora que lo pienso, ¿cómo demonios supe eso!?",                          # 380
    "No, solo tuve la sensación de que era así...",                            # 381
    "Esa era la verdad.",                                                      # 382
    "La verdad, de verdad solo tuve la sensación de que era así.",             # 383
    "Además, no debería hacer falta una razón.",                               # 384
    "Mmm...",                                                                  # 385
    "Izumi-san inclina la cabeza con confusión.",                               # 386
    "Todos los demás me miran con cara de interrogantes.",                     # 387
    "¿Pero eso no da igual, verdad?",                                          # 388
    "La voz de Kurumi desvía las miradas de los demás.",                       # 389
    "En fin, qué bien que nos dimos cuenta tan pronto...",                     # 390
    "Si nos hubiéramos dado cuenta al empezar a cocinar, ya sería tarde, ¿verdad?",  # 391
    "Todos asienten.",                                                         # 392
    "¿Pero qué hacemos con el arroz ahora...? Esa es la pregunta.",           # 393
    "Se me ocurre una idea: ¿y si voy a comprarlo?",                           # 394
    "Me ofrezco enseguida a ayudar.",                                          # 395
    "Supongo que era porque sentía la urgencia de salir de ahí.",              # 396
    "Al fin y al cabo, son ustedes quienes nos invitan a cenar, ¿por qué no dejo que al menos ayude un poco?",  # 397
    "Pero eso es pedir demasiado...",                                           # 398
    "No lo es. No es ningún problema.",                                        # 399
    "Izumi-san, seguro que tienes preparaciones y demás que hacer...",         # 400
    "Puedes encargarte de todo eso antes de que yo vuelva.",                   # 401
    "...Mmm... ¿Seguro?",                                                      # 402
    "Sí.",                                                                     # 403
    "Entonces, discúlpame, ¿puedo aceptar tu ofrecimiento?",                   # 404
    "¡Por supuesto!",                                                          # 405
    "¡Entonces yo también ayudaré en lo que pueda!",                          # 406
    "...¿Eh?",                                                                # 407
    "...¿Qué?",                                                               # 408
    "...¿Qué?",                                                               # 409
    "De asistente de Izumi-san, yo también prepararé un plato... ¡o algo así!",  # 410
    "Okuhiko, Haruka y yo nos quedamos tiesos ante esas palabras.",           # 411
    "E-Eso no se puede, Yuka...",                                              # 412
    "¿Por qué no?",                                                           # 413
    "Porque vas a ir de compras conmigo.",                                     # 414
    "Eso sería de mala educación, ¿verdad?",                                   # 415
    "P-Porque vas a ir de compras conmigo.",                                   # 416
    "N-No decidas las cosas por tu cuenta...",                                  # 417
    "No... no es eso... lo que quiero decir es... de verdad te necesito para ayudar...",  # 418
    "¿Eh?",                                                                    # 419
    "P-Para serte sincero, no sé nada sobre los tipos de arroz...",            # 420
    "¿No da igual cualquier tipo de arroz?",                                   # 421
    "¡Por supuesto que no! Si me equivocara y comprara arroz glutinoso, eso sería algo que no podría deshacer...",  # 422
    "¿Verdad, Okuhiko?",                                                       # 423
    "¡Tienes toda la razón!",                                                  # 424
    "¿Verdad, Haruka?",                                                        # 425
    "¡Sí!",                                                                   # 426
    "¿Ven? Esa es mi razón...",                                                # 427
    "Mmm... parece poco probable, pero...",                                    # 428
    "Bueno, supongo que podría pasar.",                                        # 429
    "¿No? ¿No les parece?",                                                    # 430
    "Entonces, ¡apuremos y salgamos ya!",                                      # 431
    "Sin esperar la respuesta de Yuka, la empujo con fuerza por la espalda hacia fuera de la tienda...",  # 432
    "S-Sería de mala educación, ¿verdad?",                                     # 433
    "¿De mala educación?",                                                     # 434
    "Sí... piénsalo un segundo, ¿quieres? Si fueras la anfitriona, ¿qué pensarías?",  # 435
    "¿Cómo te sentirías si la persona a la que invitaste dijera que quiere “ayudar”...?",  # 436
    "Mmm...",                                                                  # 437
    "...Ya entiendo... Sí, eso sería de mala educación.",                     # 438
    "¿Verdad? Entonces pórtate bien, siéntate y espera!",                      # 439
    "Sí. Me alegra mucho que quieras ayudar, pero por hoy, déjanos a nosotras♪",  # 440
    "Entendido. Hoy me porto bien y espero en silencio.",                       # 441
    "Uf...",                                                                   # 442
    "La esquivé...",                                                           # 443
    "Por cierto, ¿Izumi-san? Dijiste “nosotras” ahora, ¿quiere decir que...?",  # 444
    "¡Sí♪ ¡Kurumi también ayuda!",                                             # 445
    "Kurumi también es empleada de esta tienda...",                            # 446
    "Aunque con eso de servir y preparar los platos es con lo único que puedo...",  # 447
    "Tras decir esto, Kurumi saca la lengua como una niña.",                   # 448
    "Entonces, me voy enseguida si quiero ir rápido.",                         # 449
    "Corro hasta la puerta y agarro fuerte la manija.",                        # 450
    "Pero...",                                                                 # 451
    "(Ir solo se siente un poco solitario...)",                                # 452
    "Los demás solo están esperando de todas formas, así que podría invitar a alguno.",  # 453
    "Decido...",                                                               # 454
    "Hablarle a Haruka",                                                       # 455
    "Hablarle a Saki",                                                         # 456
    "Decido hablarle a Haruka.",                                               # 457
    "Oye, ¿Haruka? ¿Te importaría... ir de compras conmigo?",                 # 458
    "...",                                                                     # 459
    "Haruka no responde.",                                                     # 460
    "No... si no quieres, no pasa nada...",                                    # 461
    "Haruka desvía la mirada hacia un lado.",                                  # 462
    "Pasa unos segundos considerándolo...",                                    # 463
    "...Y al poco, se levanta en silencio.",                                   # 464
    "Aunque no dice palabra, queda claro que acepta mi invitación.",           # 465
    "¡Esa es la actitud!",                                                     # 466
    "Haruka pasa de largo a mi lado en silencio, como ignorando mis palabras alegres.",  # 467
    "Sale sola al exterior.",                                                  # 468
    "¡O-Oye, espérame, Haruka!",                                              # 469
    "La persigo agitadamente...",                                              # 470
    "...Decido hablarle a Saki.",                                               # 471
    "Oye, ¿Saki...-san? ¿Te importaría... ir de compras conmigo?",             # 472
    "¿Con...migo?",                                                            # 473
    "Sí.",                                                                     # 474
    "¿Por qué?",                                                              # 475
    "¿Por qué? Aunque me lo preguntes...",                                     # 476
    "No... si no quieres, no pasa nada...",                                    # 477
    "Nunca dije que no quisiera, pero...",                                     # 478
    "...",                                                                     # 479
    "¡Vale, te acompaño!",                                                     # 480
    "En fin, esperar aquí sería aburrido.",                                    # 481
    "¡Esa es la actitud!",                                                     # 482
    "Saki se escabulle a mi lado, como ignorando mis palabras alegres.",       # 483
    "Sale sola al exterior.",                                                  # 484
    "¡O-Oye, espérame, Saki...-san!",                                         # 485
    "La persigo agitadamente...",                                              # 486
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
