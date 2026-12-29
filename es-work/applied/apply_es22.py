# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D2A_6.txt (190 bloques).
Ninguna linea EN lleva secuencias de control: ninguna ES debe llevarlas."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D2A_6.txt"

ES = [
    "Como ninguno tenía nada especialmente pendiente, aceptamos la propuesta de Kurumi y Yuka.",  # 1
    "Por supuesto, nuestro objetivo no era el atún, pero...",                    # 2
    "Ahora mismo, esas dos ruidosas chicas, de la mano, saltan por Moon Beach.",  # 3
    "Y por alguna razón, Haruka está con ellas. Kurumi le lleva de la mano y Haruka, con paso torpe y expresión de perplejidad, es arrastrada por la playa.",  # 4
    "Seguramente esas dos la arrastraron.",                                      # 5
    "Verlas era de por sí entrañable...",                                       # 6
    "¿Qué se puede pescar por aquí, Izumi-san?",                                 # 7
    "Okuhiko inclina un poco la cabeza mientras le pregunta a Izumi-san.",       # 8
    "A ver... bueno, hay de todo lo que se pueda pescar...",                     # 9
    "Pero todos son novatos. ¿Qué tal si apuntamos a jurel, sardina o caballa?",  # 10
    "Ah, ¿y el equipo?",                                                         # 11
    "Lo alquilamos en la tienda de pesca del puerto... Más aún porque cañas y carretes son caros.",  # 12
    "¿El puerto? Entonces no pescamos en Moon Beach...",                          # 13
    "Sí. En las rocas de aquí se puede pescar, pero el puerto es más seguro.",   # 14
    "Además, allá se pesca mucho mejor.",                                        # 15
    "Mmm... Con lo mucho que llevas aquí, sabes de todo.",                       # 16
    "Bueno, la información es una de mis herramientas de trabajo.",              # 17
    "Ya veo...",                                                                  # 18
    "Terminado de hablar, Izumi-san camina hasta un estacionamiento un poco apartado de Lunabeach.",  # 19
    "La seguimos y encontramos allí estacionada una camioneta ligera blanca de trabajo.",  # 20
    "Un modelo antiguo que ya no se ve casi nunca...",                            # 21
    "Con trozos de pintura despintados por aquí y por allá, y el chasis cubierto de óxido rojizo.",  # 22
    "¿No me digas que vas a conducir esa cosa...?",                              # 23
    "En el rostro de Saki asoman confusión y nerviosismo.",                      # 24
    "Sí. Para ir a pie está algo lejos.",                                        # 25
    "¿O sea que nosotros iremos en la plataforma de atrás?",                     # 26
    "A veces viene bien soltarse y probar el viento de la primavera a tope.",     # 27
    "Izumi-san responde sin rodeos.",                                           # 28
    "Ante esa respuesta tan franca, Saki parece resignarse.",                   # 29
    "Pero lo del camión...",                                                    # 30
    "¿No tenía la batería muerta?",                                              # 31
    "Por algún motivo, le pregunto esto a Izumi-san.",                           # 32
    "La verdad... no sé por qué...",                                             # 33
    "¿Eh...?",                                                                   # 34
    "Por un instante, la expresión de Izumi-san parece tensarse de golpe.",      # 35
    "Saki y Okuhiko se miran el uno al otro.",                                   # 36
    "El rugido de las olas en la playa retumbaba pesado, como sacudiendo el núcleo de mi cuerpo.",  # 37
    "No es verdad. Ayer, cuando fui a reponer mercancía, funcionaba perfectamente...",  # 38
    "Dicho esto, Izumi-san...",                                                  # 39
    "...se sube al asiento del conductor.",                                      # 40
    "¿A-Ah...?!",                                                                # 41
    "No puede ser...",                                                           # 42
    "¿C-Cómo...? ¿Cómo lo sabías, Makoto-kun?",                                 # 43
    "Lo del arroz ayer, el terremoto... y luego hoy... esto...",                 # 44
    "¿Tendrá que ver con lo que dijiste ayer...?",                               # 45
    "Equivocar el tema",                                                         # 46
    "Volver a hablar de la “premonición”",                                       # 47
    "No, no creo que sea eso.",                                                 # 48
    "Elijo cambiar de tema.",                                                    # 49
    "De otro modo, pasará lo mismo que ayer... si digo que tuve una premonición, nadie me creerá.",  # 50
    "No quería volver a vivir la desagradable sensación de ser un sospechoso acusado en falso.",  # 51
    "Después de todo, esa cosa no parece muy bien mantenida...",                # 52
    "Solo con verla pensé: “esto no se va a mover en la vida”.",                 # 53
    "...",                                                                       # 54
    "Izumi-san me mira con expresión de escepticismo.",                          # 55
    "Mira, dicen que “las casualidades vienen en tres”, ¿no?",                  # 56
    "“Casualidad”, dices...",                                                  # 57
    "Ay, ¿eso importa algo?",                                                   # 58
    "Pero...",                                                                   # 59
    "En fin, parece que vamos a pie.",                                           # 60
    "Si no nos apuramos, a lo mejor no nos queda tiempo para pescar, ¿verdad?",  # 61
    "Menos mal, Okuhiko cambia de conversación con soltura.",                    # 62
    "Aun así, tiene razón: la única forma de llegar al puerto es caminando.",    # 63
    "Sí, sí. Si nos quedamos de brazos cruzados, de verdad se nos pone el sol.",  # 64
    "Evitando en lo posible la mirada de Izumi-san, apoyo a Okuhiko.",          # 65
    "Pero Makoto-kun...",                                                        # 66
    "De espaldas, oigo la voz de Izumi-san, como diciendo “no me cuadra nada de esto”.",  # 67
    "Pero finjo no oíla y acelero el paso.",                                     # 68
    "Además, el que menos lo entiende soy yo.",                                 # 69
    "¿Por qué salieron de mi boca esas palabras: “¿no tenía la batería muerta?”",  # 70
    "De algún modo, sentí que no fui yo quien lo dijo. Me envuelve esa molesta sensación de desconcierto...",  # 71
    "Sí. Yo mismo no lo entiendo bien, pero creo que piensas lo mismo.",        # 72
    "Es decir...",                                                               # 73
    "Oye, Ishihara. No será que vas a empezar a soltar la bobada de la “premonición” otra vez...",  # 74
    "...",                                                                       # 75
    "Okuhiko me adelanta y, por instinto, me deja sin palabras.",               # 76
    "Con solo ver el estado de este coche, es natural pensar que “no se va a mover en la vida”.",  # 77
    "De hecho, yo pensaba exactamente lo mismo que Ishihara...",                # 78
    "Sin ofender, Izumi-san, pero este coche no parece haberse cuidado en mucho tiempo.",  # 79
    "Las palabras de Okuhiko tenían una autoridad que no dejaba margen para objetar.",  # 80
    "(Pasó lo mismo ayer... aquí es mejor que me calle.)",                      # 81
    "Sin embargo, Izumi-san parece no tragárselo.",                              # 82
    "Pero el caso de Makoto-kun no es solo este...",                             # 83
    "¡Izumi-san, por favor! Ya, eso no importa, ¿verdad?",                      # 84
    "Pero...",                                                                   # 85
    "En fin, parece que vamos a pie.",                                           # 86
    "Si no nos apuramos, a lo mejor no nos queda tiempo para pescar, ¿verdad?",  # 87
    "Bien o mal, Okuhiko despacha el asunto de mis premoniciones, que ni siquiera cree.",  # 88
    "Aun así, tiene razón: la única forma de llegar al puerto es caminando.",    # 89
    "Oye, Izumi-san...",                                                         # 90
    "Cuando Okuhiko no escucha, le hablo en voz baja a Izumi-san.",             # 91
    "Lo de esto... la próxima vez lo hablaremos con calma...",                  # 92
    "Izumi-san busca con la mirada alguna respuesta, pero me marchan sin esperar su réplica.",  # 93
    "“La próxima vez...”",                                                      # 94
    "Izumi-san lo dice de modo que queda claro que no entiende nada de lo que pasa.",  # 95
    "Finjo no oírla y acelero el paso.",                                         # 96
    "Además, el que menos lo entiende soy yo.",                                 # 97
    "¿Por qué salieron de mi boca esas palabras: “¿no tenía la batería muerta?”",  # 98
    "De algún modo, sentí que no fui yo quien lo dijo. Me envuelve esa molesta sensación de desconcierto...",  # 99
    "Un rato camino por el apacible paisaje rural.",                            # 100
    "El trino de los pájaros y el verde de la vegetación eran todo lo contrario a mi alocada mente: totalmente en calma.",  # 101
    "De pronto, me doy cuenta de que alguien me alcanza a saltitos detrás.",    # 102
    "Ni hace falta voltear para saber que es Izumi-san.",                       # 103
    "Los demás ya me han adelantado y caminan delante de mí...",               # 104
    "Para esquivar el interrogatorio de Izumi-san, debería...",                # 105
    "Ir con Yuka",                                                              # 106
    "Ir con Kurumi y Saki",                                                     # 107
    "Ir con Haruka y Okuhiko",                                                  # 108
    "Al principio pienso en ir con Yuka, que va a la cabeza agitando la mano...",  # 109
    "...Sin embargo, me contengo a tiempo.",                                    # 110
    "Me da demasiado miedo acercarme a ella después de lo de antes.",           # 111
    "Si vuelve a gritarme, será casi imposible escapar de ella.",               # 112
    "Entonces, creo que...",                                                    # 113
    "Ir con Kurumi y Saki",                                                     # 114
    "Ir con Haruka y Okuhiko",                                                  # 115
    "Corro hasta Kurumi y Saki, que caminan juntas charlando alegremente.",      # 116
    "...Kurumi está felizísima.",                                               # 117
    "Naturalmente, como me incorporé a media conversación, no tengo ni idea de qué habla Kurumi.",  # 118
    "Normalmente pensaría dos veces antes de meterme en una conversación ajena, pero ahora mismo no puedo andarse con rodeos.",  # 119
    "Así que le pregunto a Kurumi sin rodeos: “¿Feliz por qué?”",               # 120
    "Justo entonces...",                                                        # 121
    "Por nosotras.",                                                            # 122
    "...responde Saki.",                                                        # 123
    "Le pregunté si no éramos una molestia para su vida de hermanas a solas...",  # 124
    "Por eso Kurumi dijo que estaba “felizísima”...",                           # 125
    "Vaya... ¿y tú te llevas bien hasta con esa borracha?",                     # 126
    "Echo un vistazo a Yuka, que camina delante.",                              # 127
    "¡Sí! Por alguna razón, Kurumi y Yuka-san llevan súper bien♪",              # 128
    "Bueno, ciertamente lo parecía...",                                          # 129
    "¿Y sabes qué? ¡Desde que empezaron las vacaciones de primavera, Kurumi está aquí todo el rato!",  # 130
    "Así que a Kurumi ya le aburría un poco estar solo con Onee-chan...",       # 131
    "Mmm.",                                                                      # 132
    "¿Puede Kurumi ser sincera? Hasta que llegaron ustedes ayer, Kurumi solo quería irse a casa.",  # 133
    "¿Qué? En ese caso, habías tenido que decírmelo...",                         # 134
    "Ya veo... Ahora que lo dices, Saki vino aquí por las vacaciones de exámenes de febrero...",  # 135
    "Aun así, apenas nos conocimos ayer, así que no se pudo evitar.",           # 136
    "Saki sonríe.",                                                              # 137
    "(Aun así, desde febrero es mucho tiempo...)",                              # 138
    "(¿Qué hacía Saki sola todo ese tiempo?)",                                  # 139
    "Sigo pensando en el asunto con la mente perdida...",                       # 140
    "Corro hasta Haruka y Okuhiko, que caminan juntos un poco delante de mí.",   # 141
    "En cuanto los alcanzo...",                                                  # 142
    "¿Qué pasa, Ishihara?",                                                     # 143
    "...Okuhiko me mira con desprecio manifiesto.",                             # 144
    "Nada, me preguntaba de qué hablaban.",                                     # 145
    "Pese a esa mirada, contesto con indiferencia.",                            # 146
    "Justo entonces...",                                                        # 147
    "Pesca... hablábamos de pesca.",                                             # 148
    "...Para mi sorpresa, fue la propia Haruka quien me contestó.",             # 149
    "Exacto, eso es. Así que no contigo, Ishihara.",                            # 150
    "¿Ah, sí? ¿Que no va conmigo? Si mal no recuerdo, yo también voy a pescar.",  # 151
    "Pero Ishihara, pensé que no querías ir.",                                  # 152
    "“Que no quería” es mucho decir... Bueno, cediendo al ímpetu de Yuka, a regañadientes...",  # 153
    "¿Verdad? Entonces, Ishihara, haznos el favor de irte por allá.",           # 154
    "Haruka-chan y yo, en cambio, estamos a favor de ir a pescar. No hace falta un amargado como tú que baje la moral.",  # 155
    "Estuve por decirle: “¡Ni siquiera había moral que bajar, ¿verdad!”, pero lo dejé pasar...",  # 156
    "A este tipo lo dejo estar.",                                               # 157
    "Más que eso, me interesaba saber por qué Haruka estaba a favor.",          # 158
    "Entonces le pregunto: “¿Por qué querías ir a pescar?”",                     # 159
    "¡Qué tonto! ¿Ni eso entiendes?",                                           # 160
    "Okuhiko me mira con desdén.",                                               # 161
    "La pesca es un duelo a muerte entre el pez y el hombre. Un juego magnífico y romántico que exige tácticas sutiles.",  # 162
    "Si hablas de la sensación maravillosa cuando pica, es algo que las palabras no pueden expre-",  # 163
    "Porque quiero sentirla.",                                                   # 164
    "De pronto, Haruka murmura esto.",                                          # 165
    "Porque quiero... sentirlo.",                                               # 166
    "...¡Claro! ¡Eso es! En resumen, de eso se trata.",                         # 167
    "Quiero probar a tocar un pez vivo.",                                       # 168
    "Sí, sí, entiendo. Es decir... esa sensación al contacto con la naturaleza, eh, cómo decirlo...",  # 169
    "Quiero tocar el corazón de un pez vivo.",                                  # 170
    "...¿Eh?!",                                                                 # 171
    "Quiero sentir sus latidos con las yemas de mis dedos.",                    # 172
    "Para oír... el eco de la vida...",                                          # 173
    "La palma de Haruka se posa suavemente sobre su pecho.",                    # 174
    "Era como si estuviera a punto de hundirse en su propio interior.",         # 175
    "Hasta el mismísimo Okuhiko se quedó sin palabras.",                        # 176
    "Después de eso, todos guardamos silencio un buen rato...",                 # 177
    "Por fin llegamos al distrito comercial.",                                  # 178
    "Nuestro destino está justo al otro lado del mercado de pescado.",           # 179
    "Allí, Izumi-san reúne todo el equipo necesario en la tienda de pesca cercana.",  # 180
    "Bueno, ¿nos vamos?",                                                       # 181
    "Izumi-san toma el mando tras repartir el equipo a cada uno.",              # 182
    "Siguiendo esa señal, todos, curioseando carretes y anzuelos, empezamos a movernos hacia el puerto.",  # 183
    "Estoy a punto de dar el siguiente paso...",                                # 184
    "Un momento.",                                                              # 185
    "...Izumi-san me agarra del antebrazo y me retiene.",                      # 186
    "Lo de antes... lo hablaremos con calma más tarde, ¿eh, Makoto-kun?",       # 187
    "Izumi-san me deja esas palabras y se marcha.",                             # 188
    "Su tono era amable, pero en el fondo de sus pupilas había una luz afilada.",  # 189
    "Era una mirada amenazante que, por instinto, me hizo estremecerme.",       # 190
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
