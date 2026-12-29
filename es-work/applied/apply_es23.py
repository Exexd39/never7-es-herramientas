# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D2A_7.txt (180 bloques).
Ninguna linea EN lleva secuencias de control: ninguna ES debe llevarlas.
Bloques 71/72 son opciones de eleccion; 145-153 y 170-180 repiten lineas."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D2A_7.txt"

ES = [
    "Oye, Makoto...",                                                           # 1
    "Pocos minutos después, otra persona me sujeta del brazo y me hace detener.",  # 2
    "Me doy la vuelta y veo que...",                                            # 3
    "...Maldita sea... ¿por qué precisamente ella?",                            # 4
    "Oye, ojalá pesquemos un montón de atún.",                                  # 5
    "Con una voz estridentemente aguda, intento zafar la mano de Yuka.",        # 6
    "¿Eh? ¿Atún?",                                                              # 7
    "........¿Qué es eso?",                                                      # 8
    "Yuka frunce el ceño.",                                                     # 9
    "Al mirar mejor, veo que hasta el rubor que tenía antes en las mejillas ha desaparecido por completo.",  # 10
    "Si acaso, ahora tiene la cara más bien pálida.",                            # 11
    "Parece que por fin se le ha pasado la borrachera.",                         # 12
    "Pero lo de antes es lo importante...",                                     # 13
    "La palma de Yuka aprieta aún más mi brazo.",                               # 14
    "A lo mejor... deberíamos dejar la pesca.",                                 # 15
    "¿P-Por qué dices eso ahora?",                                              # 16
    "Es que, de algún modo, tengo una mala presentimiento.",                    # 17
    "Un muy... mal presentimiento...",                                          # 18
    "¿Qué dices? ¿No fuiste tú quien dijo «quiero comer atún fresco»?",         # 19
    "Lo sé... lo sé... pero...",                                                # 20
    "¿Vas a decir «es que estaba borracha cuando lo dije»...?",                 # 21
    "No. No va por eso...",                                                     # 22
    "Bueno, de todas formas, no podemos cancelar todo de golpe por un capricho tuyo.",  # 23
    "Los demás están bastante entusiasmados con esto...",                       # 24
    "Con la punta de la caña, señalo a los demás, que van por delante.",         # 25
    "Pero...",                                                                  # 26
    "Antes de poder decir algo más, Yuka se traga las palabras.",               # 27
    "Su mirada aguachada parecía quejarse de una insatisfacción que no podía articular.",  # 28
    "¿Y qué mala presentimiento es ese, al fin y al cabo?",                     # 29
    "Le pregunto esto.",                                                        # 30
    "No sé explicarlo con claridad. Pero es vago... solo una sensación de ansiedad...",  # 31
    "¿Ansiedad?",                                                               # 32
    "Por ejemplo, a ver...",                                                    # 33
    "Como ver a alguien de pie sobre una pila de libros, intentando alcanzar algo del estante de arriba.",  # 34
    "¿No te pondrías nervioso al ver eso?",                                     # 35
    "Entiendo a qué te refieres... pero la pesca no tiene nada que ver con estar de pie sobre una pila de libros.",  # 36
    "¡Vaya, ni siquiera lo entiendes!",                                          # 37
    "¡Lo entiendo, lo entiendo!",                                               # 38
    "La verdad es que no entendía nada, pero no se me ocurría otra cosa que decir.",  # 39
    "Asiento con un «sí, sí» mientras le aparto suavemente la mano del brazo y le doy una palmadita en la espalda.",  # 40
    "Empujoncito mediante, Yuka arranca a caminar hacia el puerto a regañadientes.",  # 41
    "Nos envuelve un olor penetrante de la marea. Los pescadores están esparcidos por el espigón. Una escena de una calma apacible.",  # 42
    "De pie en el espigón, Yuka se da vueltas con el dedo en el sedal. En su rostro aún se nota la inquietud.",  # 43
    "Un mal presentimiento, eh...",                                             # 44
    "Yuka, ¿me aguantas un momento?",                                           # 45
    "¿Qué?",                                                                    # 46
    "Lo que dijiste antes, ¿fue una premonición...?",                           # 47
    "Yuka contorsiona la expresión. Justo cuando iba a continuar...",           # 48
    "―De pronto resuena la voz de Saki.",                                        # 49
    "Yuka y yo nos giramos.",                                                   # 50
    "En el espigón, vemos a Saki que acaba de zafarse de Haruka.",              # 51
    "Haruka, en cambio, no se da por vencida y le corta el paso. No se oye de qué hablan. Pero jamás había visto a Haruka tan enojada.",  # 52
    "Saki, con cara de exasperación, niega con la cabeza y la rechaza. Luego corre hacia el extremo del espigón.",  # 53
    "Okuhiko se acerca a Haruka, que se ha quedado inmóvil como una estatua.",  # 54
    "¿Qué habrá pasado?",                                                       # 55
    "Sí, vamos a ver.",                                                          # 56
    "Y entonces, justo cuando empezamos a correr...",                           # 57
    "¡¡¡Aaaaah!!!",                                                             # 58
    "El grito de Saki resuena al tiempo con el estruendo de una ola.",          # 59
    "¡Qué ola más colosal! Una ola inmensa golpea el espigón levantando un manto de agua.",  # 60
    "Al golpear, la ola se traga a Saki y la arrastra mar adentro.",            # 61
    "Me quedé paralizado. Un suceso tan repentino me había robado el sentido de la realidad..",  # 62
    "Era como ver una escena de película...",                                   # 63
    "¡En ese instante!",                                                        # 64
    "Izumi-san sale corriendo y se lanza al mar desde el extremo del espigón!",  # 65
    "(I-Izumi-san...!! ¡Eso es un suicidio...!!)",                              # 66
    "Agarro a Yuka de la mano y corremos hacia el extremo.",                     # 67
    "Cuando llegamos allí, en el mar no había rastro ni de Saki ni siquiera de Izumi-san.",  # 68
    "Okuhiko, Haruka y Kurumi también llegan corriendo. El rostro de Kurumi estaba completamente desencajado.",  # 69
    "Yo...",                                                                     # 70
    "Saltar al agua para salvarlas.",                                           # 71
    "Rezar por su seguridad.",                                                  # 72
    "Me lanzo yo también al mar para salvarlas.",                               # 73
    "Fijo la vista en el mar enfurecido.",                                      # 74
    "!! ...¿M-Makoto, no estarás pensando...!?",                                 # 75
    "Yuka se sobresalta al darse cuenta de lo que estoy a punto de hacer.",     # 76
    "¡No! ¡Podrías ahogarte si haces eso!",                                     # 77
    "¿¡Y entonces qué hacemos!? ¿¡Vas a decir que nos quedemos aquí a mirar!?",  # 78
    "Pero... ¡¡Pero!!",                                                         # 79
    "¿Por qué...?",                                                             # 80
    "Confundida por nuestra discusión, Haruka pregunta esto.",                   # 81
    "¿Por qué...? ¿Por qué te desesperas tanto, Makoto?",                       # 82
    "Porque... ¡Saki... e Izumi-san podrían morir!",                            # 83
    "Aun así, tú no estás en peligro, ¿verdad?",                                # 84
    "Pero hay que salvarlas... ¿entiendes, Haruka?",                            # 85
    "...",                                                                      # 86
    "No entiendo...",                                                           # 87
    "Aunque quizá sea inútil, siento que quiero salvarlas... Eso es empatía.",  # 88
    "........Empatía...",                                                       # 89
    "Haruka baja la cabeza, reflexionando. ¿De verdad no lo entenderá...?",     # 90
    "...",                                                                      # 91
    "Me dispongo a lanzarme al mar... pero entonces alguien me agarra del brazo.",  # 92
    "...Era Kurumi.",                                                           # 93
    "Creé en... Onee-chan... Seguro que está bien...",                          # 94
    "Los ojos de Kurumi se llenan de lágrimas.",                                # 95
    "Kurumi... el sufrimiento de Kurumi debe ser mucho mayor que el mío ahora mismo. Izumi-san es su hermana de sangre.",  # 96
    "Aun así, no, precisamente por eso... Kurumi cree en Izumi-san.",            # 97
    "........Entendido. Yo también voy a confiar en Izumi-san.",                # 98
    "Una vez más, contemplo el mar embravecido.",                               # 99
    "Por eso... ¡¡tienen que volver sin novedad!! Izumi-san... ¡Saki...!",      # 100
    "Saki... Izumi-san... ¡Por favor, estén a salvo!",                          # 101
    "Rezo por su seguridad.",                                                   # 102
    "La ola forma un remolino. Estamos en silencio, sin movernos. Como si habláramos o nos moviéramos un poco, todo terminaría.",  # 103
    "Como si el tiempo se hubiera congelado.",                                  # 104
    "La ola empieza a retirarse en silencio... Entonces asoman las caras de Izumi-san y Saki. De pronto, parece que el tiempo vuelve a moverse y la angustia de todos se disipa.",  # 105
    "¡¡¡Onee-chaaaan!!!",                                                       # 106
    "¡¡¡Sakiiiiii!!",                                                           # 107
    "Solo se nota que Izumi-san se desespera moviendo los brazos en el agua. Parece que Saki está inconsciente. Una ola gigante avanza y, montada en su fuerza, Izumi-san es arrojada al dique con el cuerpo de Saki.",  # 108
    "Nosotros corremos hacia ellos. Bajamos hasta el borde del dique. El rostro de Saki, sostenida por Izumi-san, está completamente pálido. Por algún motivo, su expresión tiene una belleza que eriza la piel.",  # 109
    "Quizá por eso, ninguno de nosotros se atrevió a tenderles la mano, con los pies clavados en el suelo.",  # 110
    "Por fin, Izumi-san, empapada hasta los huesos, se yergue con firmeza. Le entrega Saki a Okuhiko, que estaba más cerca, y escala el dique.",  # 111
    "¿M-Mientras tanto, me la cuidan? Voy a buscar ayuda...!",                  # 112
    "¡K-Kurumi también!",                                                      # 113
    "Kurumi sale tras de Izumi-san como un resorte. Yo seguía paralizado en la orilla. No era solo yo. Yuka y Haruka estaban igual...",  # 114
    "¡Saki-chan! ¡Saki-chan...!",                                              # 115
    "Okuhiko tendió a Saki sobre el dique y le daba palmadas en las mejillas.",  # 116
    "¿Ya estás en ti? ¿Me reconoces?",                                          # 117
    "Nosotros nos acercamos apresuradamente. Saki abre apenas los ojos y mira con desconcierto a Okuhiko.",  # 118
    "Oigo el bullicio de mucha gente acercándose. Cuando me giro, veo a Izumi-san al frente, con Kurumi detrás.",  # 119
    "¿Saki-chan, ya estás en ti?",                                              # 120
    "Asiento, e Izumi-san suspira aliviada y se arrodilla en el suelo.",        # 121
    "Detrás, Kurumi la sostiene con desesperación. Vuelvo la vista a Saki, que seguía mirando fijamente a Okuhiko...",  # 122
    "Fuimos a una clínica justo al final del distrito comercial. Su única habitación tenía el papel pintado descascarillado por aquí y por allá.",  # 123
    "La cama donde yace Saki chirriaba de muelles con cada movimiento.",        # 124
    "Aunque Saki no tenía heridas ni moretones y estaba perfectamente consciente, el médico la revisó por precaución.",  # 125
    "No había nada especialmente grave, pero el médico dijo que debía descansar y observarse un rato.",  # 126
    "Dijo que solo haría falta una noche.",                                      # 127
    "Pero me alegro. Por un momento no sabía qué iba a pasar.",                  # 128
    "Parece que a los humanos no les resulta tan fácil morirse.",               # 129
    "“¿Qué es eso?”",                                                            # 130
    "(¿Qué se supone que significa...?)",                                        # 131
    "¿Qué es eso? Parece que quisieras morirte.",                                # 132
    "No es eso lo que quise decir.",                                             # 133
    "Si es así, entonces deberías estar de enhorabuena.",                        # 134
    "Pero el hecho de que esté viva también es cuestión de pura casualidad.",    # 135
    "Oye, en estas cosas la forma de decirlo importa...",                        # 136
    "Bueno, ¿y qué? Lo importante es que no pasó nada.",                         # 137
    "Bueno, eso es cierto, pero...",                                             # 138
    "Cierto. No es que a ti te hubiera tragado una ola.",                        # 139
    "Oye, anda ya...!",                                                         # 140
    "¡Ya para, Makoto!",                                                        # 141
    "Ishihara, ¿no tienes sentido común? ¿Dónde crees que estamos?",            # 142
    "Oye, oye, ¿solo yo?",                                                      # 143
    "Ya, ya, bastante. Más importante: ¿y ahora qué? Parece que no todos podemos quedarnos aquí con Saki-chan todo el rato.",  # 144
    "No hace falta.",                                                           # 145
    "Al oírme, Saki se da la vuelta con aire desdeñoso. Vaya, qué se puede esperar de una señorita mimada...",  # 146
    "En fin, ¿y si nos vamos a mi tienda a calmarnos? En cuanto a Saki-chan... Ya sé. Kurumi, quédate con ella.",  # 147
    "¿Eh? ¿Solo Kurumi?",                                                       # 148
    "De vez en cuando tienes que ser útil a los demás. Vamos, como no le entregaste la pizza a Saki-chan, sirve de expiación.",  # 149
    "¡Aaah―, no vale! Aunque no fue culpa de Kurumi...",                        # 150
    "¿No le vas a hacer caso a tu hermana?",                                     # 151
    "...¿Y por qué lo tienes que decir así...? Vale, ya lo sé, ¡bah!",           # 152
    "Dejamos a Kurumi con las mejillas hinchadas en la habitación y, de momento, decidimos volver a Lunabeach.",  # 153
    "(¿Qué se supone que significa...?)",                                        # 154
    "¿Quería... morirse Saki...?",                                              # 155
    "Contemplo a Saki e intento leer su estado de ánimo.",                      # 156
    "...Hasta ahora, en Saki no había visto signos de que quisiera morirse.",    # 157
    "Entonces probablemente no eran sus verdaderos sentimientos. Si es así...",  # 158
    "En fin, tengo que darles las gracias. Les agradezco de verdad.",           # 159
    "Saki lo dice sin mirar a nadie a los ojos.",                                # 160
    "Saki... ¡así no se agradece!",                                             # 161
    "Ofendida por la actitud de Saki, Yuka le grita.",                          # 162
    "Bueno, ¿y qué? Lo importante es que no pasó nada.",                         # 163
    "Bueno, eso es cierto, pero...",                                             # 164
    "Cierto. No es que a ti te hubiera tragado una ola.",                        # 165
    "¡Saki, ya basta...!",                                                      # 166
    "Ya, para, Yuka. Es suficiente.",                                           # 167
    "Calmo a Yuka. Creo que entiendo los sentimientos de Saki.",                # 168
    "Probablemente... Saki simplemente se avergüenza. Es ese tipo de chica.",   # 169
    "Más importante: ¿y ahora qué? Parece que no todos podemos quedarnos aquí con Saki-chan todo el rato.",  # 170
    "No hace falta.",                                                           # 171
    "Al oír a Yuka, Saki se da la vuelta con aire desdeñoso.",                   # 172
    "(Bah, qué se puede esperar de una señorita mimada...)",                    # 173
    "En fin, ¿y si nos vamos a mi tienda a calmarnos? En cuanto a Saki-chan... Ya sé. Kurumi, quédate con ella.",  # 174
    "¿Eh? ¿Solo Kurumi?",                                                       # 175
    "De vez en cuando tienes que ser útil a los demás. Vamos, como no le entregaste la pizza a Saki-chan, sirve de expiación.",  # 176
    "¡Aaah―, no vale! Aunque no fue culpa de Kurumi...",                        # 177
    "¿No le vas a hacer caso a tu hermana?",                                     # 178
    "...¿Y por qué lo tienes que decir así...? Vale, ya lo sé, ¡bah!",           # 179
    "Dejamos a Kurumi con las mejillas hinchadas en la habitación y, de momento, decidimos volver a Lunabeach.",  # 180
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
