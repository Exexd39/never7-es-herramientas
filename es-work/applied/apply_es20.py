# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D2A_4.txt (144 bloques).
Solo los bloques 97 y 98 replican codigos EN (%K intermedio).
La habla tomada de Yuka se traslada a espanol tartamudeado/arrastrado."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D2A_4.txt"

ES = [
    "Esta sí que es vida... ¿verdad?",                                          # 1
    "Yuka y yo nos sentamos en dos tumbonas junto a la piscina, mirando a los niños jugar inocentemente en el agua.",  # 2
    "El refrescante sonido del agua y las risas de los niños... La cálida luz del sol y una cerveza de primera...",  # 3
    "Eso es. Ahora mismo tiene en los labios una copa de cerveza de barril, saboreando la espuma blanca del vaso.",  # 4
    "¡Y aún después de haberme dicho que estaba loco por tomar cerveza de día...! ¡Qué hipócrita!",  # 5
    "Eso es. Ahora mismo tiene en los labios una copa de cerveza de barril, bebiéndose la espuma blanca del vaso.",  # 6
    "¿Oe? ¿No te parece?",                                                      # 7
    "Aun pidiendo mi aprobación, lo que aprieto en la mano derecha es una copa de cola rematada.",  # 8
    "Para colmo, la cola está tan plana que parece más bien agua...",           # 9
    "Pase lo que pase, esta no es una situación en la que pueda empatizar con ella.",  # 10
    "Es decir, gracias a Yuka, me tocó esta cola plana que parece agua.",       # 11
    "Pase lo que pase, esta no es una situación en la que pueda empatizar con ella.",  # 12
    "Estaría bueno que esto siguiera así para siempre...",                      # 13
    "Me encantaría poder seguir viviendo como si flotáramos así en un sueño...",  # 14
    "Pero si esto siguiera así para siempre, ¿no crees que eventualmente te cansarías?",  # 15
    "¿Crees?",                                                                  # 16
    "Sí.",                                                                      # 17
    "Pero por lo pronto, me encantaría quedarme aquí todo el tiempo que quisiera hasta cansarme.",  # 18
    "...",                                                                      # 19
    "Cuando este campamento termine, la escuela arranca enseguida, ¿verdad?",   # 20
    "Aburridas clases y aburrido trabajo... ¡Esos días corrientes que dan ganas de gritar!",  # 21
    "Para mí, ese mundo es infinitamente tedioso.",                             # 22
    "Bueno, puede que tengas razón...",                                         # 23
    "Mientras habla de eso, Yuka lleva delicadamente la copa a los labios...",   # 24
    "...y se la traga de un trago.",                                            # 25
    "La baja como si fuera un marinero.",                                       # 26
    "(¿Estará bien, esa?)",                                                    # 27
    "Un poco me preocupé.",                                                     # 28
    "¡Shalón!!",                                                                # 29
    "¡Whoa!!",                                                                  # 30
    "La aparición repentina de Okuhiko hace que casi se me resbale de las manos la copa.",  # 31
    "Perdonen que interrumpa.",                                                  # 32
    "¿Q-Qué demonios fue eso?",                                                 # 33
    "Bueno, supongo que a estas alturas todos deben tener hambre.",            # 34
    "¡Ah! Ahora que lo dices, no hemos comido nada desde la mañana...",        # 35
    "¿Verdad? Por eso, justo ahora, estoy reuniendo a todos para comer.",      # 36
    "Ya veo. Gracias por avisarnos.",                                          # 37
    "Mira, ¿ves esa sombrilla allá junto a la cafetería?",                     # 38
    "Con el ademán de un tenor de ópera, Okuhiko señala en esa dirección.",    # 39
    "Ya tengo reservados asientos allá.",                                       # 40
    "Vaya, qué detallista eres, ¿eh, Okuhiko?",                                # 41
    "Ay, no es nada. No es para tanto.",                                       # 42
    "Bueno, tengo que buscar a Haruka-chan, así que me despido...",            # 43
    "Okuhiko se peina el largo pelo...",                                        # 44
    "¡Chao♪",                                                                   # 45
    "...dejándonos esas palabras.",                                             # 46
    "“Chao”...",                                                                # 47
    "Yuka y yo nos quedamos mirándolo marchar en un silencio incómodo...",     # 48
    "...Bueno, ¿nos vamos?",                                                    # 49
    "Yuka me da una palmadita en la rodilla y se levanta.",                    # 50
    "Le echo un vistazo a la copa de Yuka: está vacía.",                       # 51
    "(Yuka... ¿será alcohólica o algo así...?)",                               # 52
    "Pensando eso, camino hacia la sombrilla junto a Yuka...",                 # 53
    "“En un sueño...”",                                                        # 54
    "¡Ah! ¡Hablando de sueños...!",                                            # 55
    "?",                                                                       # 56
    "Lo de ayer lo siento de verdad.",                                          # 57
    "¿Eh? ¿De qué?",                                                           # 58
    "¡Lo de ayer por la mañana! ¿Sabes? Como que estaba medio dormida...",     # 59
    "¿Ah, eso?",                                                               # 60
    "Bueno, eso me imaginé...",                                                  # 61
    "Era como la continuación de un sueño...",                                  # 62
    "Era como si despertara de un sueño dentro de otro sueño...",               # 63
    "Mmm...",                                                                   # 64
    "¿Y qué clase de sueño era?",                                               # 65
    "Eumm... es difícil de explicar...",                                         # 66
    "En fin, fue un sueño muy desagradable.",                                  # 67
    "El peor posible... un sueño desesperanzador.",                             # 68
    "¿Un sueño desesperanzador? ¿Puedes ser más específico?",                  # 69
    "Mmm... es que, aunque me lo digas...",                                     # 70
    "La verdad es que no lo recuerdo bien...",                                  # 71
    "...",                                                                      # 72
    "¡Ah! Pero sí sé...",                                                       # 73
    "Que...",                                                                   # 74
    "¡Shalón!!",                                                                # 75
    "!!!",                                                                      # 76
    "La aparición repentina de Okuhiko hace que casi se me resbale de las manos la copa.",  # 77
    "Perdonen que interrumpa.",                                                 # 78
    "¿Eh? Qué pasa, Okuhiko-kun?",                                             # 79
    "Bueno, supongo que a estas alturas todos deben tener hambre.",            # 80
    "Ah, ya veo... Ahora que lo dices, no hemos comido nada desde la mañana...",  # 81
    "¿Verdad? Por eso, justo ahora, estoy reuniendo a todos para comer.",       # 82
    "Gracias por avisarnos.",                                                   # 83
    "Mira, ¿ves esa sombrilla allá junto a la cafetería?",                     # 84
    "Con la agilidad de un tenor de ópera, Okuhiko señala en esa dirección.",  # 85
    "Ya tenemos la mesa reservada allá.",                                       # 86
    "Qué detallista eres...",                                                   # 87
    "Ay, no es nada. No es para tanto.",                                       # 88
    "Bueno, tengo que buscar a Haruka-chan, así que me despido...",            # 89
    "Okuhiko se peina el largo pelo...",                                        # 90
    "¡Chao♪",                                                                   # 91
    "...y nos deja esas palabras.",                                            # 92
    "Bueno, ¿nos vamos?",                                                       # 93
    "Yuka me da una palmadita en la rodilla y se levanta.",                    # 94
    "¿Eh!? ...Pero todavía no hemos terminado de hab-...",                      # 95
    "Sin escucharme, Yuka camina con paso decidido hacia la sombrilla.",        # 96
    "(Un sueño desesperanzador.)%K Por alguna razón me preocupa un poco.",     # 97
    "“Pero sí sé-”%K “Pero sí sé”... ¿Qué iba a decir Yuka después?",          # 98
    "El pecho se me queda como oprimido por un presentimiento oscuro.",         # 99
    "Después de almorzar, todos se bañaron en la luz de la tarde mientras jugaban en el agua como niños.",  # 100
    "Yuka, Izumi-san, Saki y Okuhiko, como niños, se moliaron en el agua.",    # 101
    "Hasta Haruka parecía divertirse.",                                         # 102
    "Sin darme cuenta, mi mente se había liberado de la sombra de las palabras de Yuka.",  # 103
    "La intensa luz del sol no dejó el más mínimo rastro de nubes en mi corazón...",  # 104
    "Después de almorzar, nos bañamos en la luz de la tarde mientras jugábamos en el agua como niños.",  # 105
    "Yuka, Izumi-san, Saki, Okuhiko y yo nos volvimos niños tontos y nos echamos una buena de agua entre todos.",  # 106
    "Hasta Haruka parecía divertirse. Para sorpresa mía, los salpicones le sentaban muy bien...",  # 107
    "A medida que el sol se inclina, la temperatura va bajando.",              # 108
    "¿No deberíamos irnos ya?",                                                 # 109
    "Con esa sola frase de Saki, todos empiezan a la vez a prepararse para volver.",  # 110
    "Sin embargo, había una sola persona que aún tambaleaba por la piscina. Esa persona se acerca a nosotros tambaleándose...",  # 111
    "¿Eh? ¿Ya nos vamo... a ir... a-ya, gua...?",                               # 112
    "...y habla.",                                                              # 113
    "Sí, ya está haciendo frío.",                                               # 114
    "Contesto lo más calmado que puedo.",                                      # 115
    "¿Fr-ío? ¿Ha-ace fr-ío?",                                                  # 116
    "Pe-pero yo no tengo na-ngún fr-ío.",                                        # 117
    "Habla con un tono de borracha de comedia.",                               # 118
    "Bueno, esto ya me lo esperaba...",                                          # 119
    "Después de almorzar, Yuka pasó el tiempo en la cafetería comprando más cerveza de barril.",  # 120
    "Que yo sepa, se bajó al menos diez copas.",                               # 121
    "Si son diez copas en unas dos horas, en cálculo simple le tocaba una cada 12 minutos.",  # 122
    "A esas alturas, cualquiera la tomaría por una borracha.",                  # 123
    "...Además, hay que ver cómo está Kurumi.",                                # 124
    "Ah, Kurumi... ¿di-di-dices Kurumi-tan? Sí, sí, sí, sí...",                 # 125
    "Si no volvemos pronto, se pondrá triste.",                                 # 126
    "H〜〜〜mm............ Es berdad.",                                          # 127
    "De algún modo, parece que logré que aceptara.",                            # 128
    "Justo cuando pienso eso...",                                              # 129
    "¡Ah!!",                                                                    # 130
    "¿Q-Qué? ¡No grites de pronto así!",                                       # 131
    "Ahora que me-me acordé de Kurumi-tan...",                                  # 132
    "¿Ka-kurumi-tan no nos está es-perando en Luna-playa?",                    # 133
    "¡Eso mismo te acabo de decir!",                                           # 134
    "O sea, que si no vol-volvemos pronto, Kurumi-tan se pondrá t-tiste, ¿no?",  # 135
    "...",                                                                      # 136
    "Me ignoró por completo...",                                                # 137
    "¡Va♪! ¡Toditititos, vamoo-os a casa♪!",                                    # 138
    "Yuka le grita a un grupo de bodyboards apoyados en un banco.",            # 139
    "Los demás ya salieron de las duchas y van camino de los vestuarios.",     # 140
    "Uf... ¡qué pena...!",                                                     # 141
    "Agarro de la mano a Yuka con firmeza y me apresuro hacia la ducha. Yuka viene detrás tambaleándose, entusiasmada cantando una canción en inglés.",  # 142
    "Al menos, eso supongo que intentaba: cantar en inglés; con lo incomprensibles que son sus palabras, cuesta saberlo.",  # 143
    "Con vergüenza, aguanto las miradas frías de los demás clientes que pasan a mi espalda.",  # 144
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
