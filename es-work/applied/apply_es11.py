# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D1N_1.txt (134 bloques).
Ninguna linea EN lleva secuencias de control: ninguna ES debe llevarlas."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D1N_1.txt"

ES = [
    "¡Listo, ya está〜!",                                                       # 1
    "Izumi-san dice esto mientras coloca en la mesa muchos platos variados. Solo con verlos se ve que son de una calidad exquisita.",  # 2
    "Una fragancia rica y reconfortante sube de la humeante sopa de calabaza...",  # 3
    "La ensalada italiana aderezada y los platos de ajo y aceite de oliva huelen de maravilla...",  # 4
    "La paella va cargada de todo tipo de pescados y mariscos, muchos con el característico aroma a mar de la bouillabaisse.",  # 5
    "Mi boca empieza a hacer agua como loca al respirar esos olores deliciosos.",  # 6
    "¡A comer!",                                                                # 7
    "Enseguida me echo a la boca una cucharada de la humeante sopa de calabaza.",  # 8
    "¡Uuuuuh...!",                                                              # 9
    "Parece que voy a desmayarme.",                                             # 10
    "Me desmayo.",                                                              # 11
    "¡Uuuuuh...!",                                                              # 12
    "Parece que voy a desmayarme.",                                             # 13
    "Está demasiado bueno...",                                                  # 14
    "Hay un abismo entre esto y lo que Yuka preparó al mediodía (si es que eso se le puede llamar comida).",  # 15
    "La diferencia entre ambos es abrumadora.",                                 # 16
    "¡Izumi-san, esto es lo máximo!",                                           # 17
    "Grito entusiasmado.",                                                      # 18
    "Me desmayo. Está demasiado bueno...",                                      # 19
    "Pierdo la conciencia un momento y, al rato, despierto con los demás inclinados sobre mí.",  # 20
    "¿E-Estás bien, Makoto-kun?",                                               # 21
    "Ah, no... estoy bien. Es que la cocina de Izumi-san estaba más rica de lo que imaginaba, y por eso...",  # 22
    "¿No estás exagerando? Parece un poco forzado...",                          # 23
    "Yuka me mira estupefacta.",                                                 # 24
    "¡Pues después de darme a comer esa porquería que llamas comida, esto parece un banquete de los dioses!",  # 25
    "No lo dije en voz alta, pero eso mismo pensé.",                             # 26
    "Ah, solo eso. Estaba segura de que, como usé unas verduras pasadas de fecha, te habías dado de comer mal.",  # 27
    "...!!",                                                                   # 28
    "Esas palabras nos helan a todos.",                                         # 29
    "¿I... Izumi-san... eso es verdad?",                                        # 30
    "La cara de Okuhiko se contrae con una expresión aterrada.",                # 31
    "¡N-No! ¡Es broma! Vaya, no se lo pueden tomar todo en serio.",              # 32
    "Izumi-san agita las manos frenéticamente, intentando desesperadamente disculparse.",  # 33
    "Ay, no me asustes así, Izumi-san! ¡Hasta repetí!",                         # 34
    "Tranquila. Con el estómago de acero de Yuka, eso es pan comido.",          # 35
    "¡Onee-chan, qué mente tan retorcida!",                                     # 36
    "Kurumi se encoge de labios protestando.",                                   # 37
    "Vaya, ya sé que estuvo mal... Perdón, a todos.",                           # 38
    "No importa. Pero esta cocina es en serio la mejor que he probado!",        # 39
    "Lo digo para echarle una mano.",                                            # 40
    "Me alegra mucho que les guste.",                                            # 41
    "Izumi-san nos mira comer feliz.",                                           # 42
    "Con esto, ni tú tienes nada que objetar, ¿verdad, Saki?",                   # 43
    "Yuka se dirige entonces a Saki.",                                          # 44
    "Mmm, bueno... no está mal.",                                               # 45
    "Aunque diga eso, se lo va poniendo en la boca a toda velocidad, plato tras plato.",  # 46
    "Como su pizza nunca llegó, quizá no haya almorzado.",                      # 47
    "Ante el voraz apetito de Saki, Izumi-san parecía muy satisfecha.",         # 48
    "En diagonal a mí, Haruka y Kurumi están sentadas la una al lado de la otra.",  # 49
    "¿Eh? ¿La comida que hace Onee-chan no es lo máximo?",                      # 50
    "Kurumi, sonriente, le pregunta esto a Haruka.",                             # 51
    "En ese momento...",                                                        # 52
    "...Haruka deja de moverse de pronto,",                                     # 53
    " y en silencio coloca la cuchara que tenía en la mano derecha sobre el plato.",  # 54
    "Todos nos quedamos en silencio...",                                         # 55
    "¿Qué pasa, Haruka?",                                                       # 56
    "Le pregunto, pero los labios de Haruka siguen bien cerrados y no se mueven.",  # 57
    "Kurumi observa con curiosidad la expresión de Haruka.",                    # 58
    "...Lo siento.",                                                            # 59
    "Lo dice con una voz pequeña, como un susurro.",                             # 60
    "¿No te sientes bien?",                                                     # 61
    "Okuhiko pregunta esto con preocupación.",                                  # 62
    "...S-Sí.",                                                                 # 63
    "Su cara ciertamente está muy pálida.",                                     # 64
    "Ahora que lo pienso, desde que llegamos Haruka se ha comportado un poco raro.",  # 65
    "...De verdad... lo siento.",                                               # 66
    "Haruka se levanta de la silla al decir esto.",                             # 67
    "¿Estás bien?",                                                             # 68
    "Preocupada, Izumi-san se acerca a Haruka.",                                # 69
    "Haruka se apoya en el brazo de Izumi-san mientras la alejan de la gran mesa... y se sienta en silencio en el asiento más apartado del mostrador.",  # 70
    "¿Kurumi... dijo algo que no debía...?",                                    # 71
    "Kurumi parece desconcertada, como sin saber qué hacer.",                   # 72
    "Sus grandes y brillantes ojos siguen llenos de inocencia.",                # 73
    "¡Ja, ja! No es eso. No pasa nada, Kurumi-chan, ¡no es culpa tuya!",        # 74
    "La voz amable de Yuka despeja por ahora el ambiente sombrío.",             # 75
    "Tras disfrutar de la maravillosa cena, volvimos a estar sentados alrededor de la enorme mesa como antes.",  # 76
    "Haruka también se ha calmado y ahora está en su asiento original.",       # 77
    "Izumi-san recoge todo cuando terminamos y nos sirve té negro de sobremesa.",  # 78
    "“¿Está bien que acepte esto?”",                                            # 79
    "No dije nada en particular.",                                               # 80
    "Izumi-san recoge todo cuando terminamos y nos sirve té negro de sobremesa.",  # 81
    "¿Está bien que aceptemos todo esto?",                                      # 82
    "Digo.",                                                                    # 83
    "¡Ya te dije que está bien! Fue mi manera de compensar por lo de antes.",   # 84
    "Izumi-san probablemente se refiere al incidente de la pizza.",             # 85
    "Pero aunque entienda que quiera compensar a Saki, no creo que nosotros merecamos tanta hospitalidad...",  # 86
    "¿Alcanza el té para todos?",                                              # 87
    "Izumi-san se asegura de que todos tengamos taza de té.",                   # 88
    "En ese momento...",                                                        # 89
    "De verdad, lo siento por las molestias.",                                  # 90
    "...Dice Okuhiko.",                                                         # 91
    "Parece que, por la forma en que lo dijo, no se nota mucha vergüenza...",    # 92
    "Por cierto, ¿Izumi-san?",                                                  # 93
    "¿Mm?",                                                                    # 94
    "Dijo esto antes, ¿verdad? “De noche, esta tienda es a la vez restaurante y bar”...",  # 95
    "Lo dije, ¿y qué?",                                                        # 96
    "Entonces, ¿acaso cerraste la tienda antes de hora hoy por nosotros?",      # 97
    "¿Eh?",                                                                    # 98
    "Ahora que lo dice, tiene razón.",                                          # 99
    "Mientras comíamos, no ha entrado ni un solo cliente...",                   # 100
    "Entonces, ¿reservaste el local solo para nosotros?",                       # 101
    "¡Kyajajajaja! ¡No, no!",                                                   # 102
    "Kurumi de pronto soltó una carcajada, agarrándose las costillas.",         # 103
    "¡Estamos abiertos todo el rato! ¡Esto es normal en nuestra tienda!",       # 104
    "Es decir, abiertos pero sin clientes.",                                     # 105
    "Bueno... de noche...",                                                     # 106
    "Es verdad... pero de día tampoco vienen muchos clientes, ¿verdad?",        # 107
    "Bueno... es temporada baja.",                                              # 108
    "Izumi-san no parece contenta al admitirlo.",                               # 109
    "Pero es extraño que este sitio no tenga clientes a pesar de tan buena comida... ¿no?",  # 110
    "Es que casi todos se van a... Tsukiya.",                                   # 111
    "¿“Tsukiya”?",                                                             # 112
    "¡Se ve desde aquí! ¡Ese edificio tan enorme!",                             # 113
    "Mirando en la dirección que señala Kurumi, vemos en la oscuridad un edificio blanco iluminado con fuerza.",  # 114
    "Ese es el Tsukiya Hotel. La competencia directa de esta tienda.",          # 115
    "Mmm...",                                                                   # 116
    "Puede parecer lujoso, pero en realidad es un hotel de precios populares.",  # 117
    "En la planta más alta hay un restaurante con vistas, mucho más barato que aquí, y la vista es simplemente increíble...",  # 118
    "Pero no tiene clase.",                                                     # 119
    "Saki lo despacha con una sola frase.",                                     # 120
    "El paisaje de aquí es igual de bueno. Ese sitio es solo chillón...",       # 121
    "Lo único que tiene se llama “afectación”.",                               # 122
    "¿Verdad? ¡Es tan, tan, tan, tan verdad!",                                  # 123
    "¡Vaya, Saki-chan! ¡Tienes buen ojo!",                                      # 124
    "Izumi-san llena de elogios a Saki.",                                       # 125
    "...No, no es que esté defendiendo esta tienda ni nada.",                   # 126
    "Sin embargo, es obvio que miente.",                                        # 127
    "Odia que le den la razón, así que lo niega...",                            # 128
    "Definitivamente es clase de persona que dice lo contrario de lo que piensa.",  # 129
    "Izumi-san sonríe alegremente mientras sus manos juegan con una cucharilla.",  # 130
    "Parece entender el verdadero significado de las palabras de Saki.",        # 131
    "¡Además, tienen piscina climatizada!",                                     # 132
    "Kurumi era la única que se lo tomaba en serio.",                           # 133
    "Al escuchar esa frase tan fuera de lugar, todos soltamos una carcajada espontánea...",  # 134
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
