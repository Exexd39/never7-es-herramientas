# -*- coding: utf-8 -*-
"""Plantilla de aplicacion POR LOTE: reemplaza los placeholders de los bloques
globales [START, START+len(ES)-1] del capitulo indicado. No toca el resto."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D3N_2.txt"
START = 451   # numero de bloque global del primer item de ES

ES = [
    "Le tiendo la mano en silencio.",  # 1
    "Yuka vacila un instante antes de tomar, despacio, mi palma abierta.",  # 2
    "Tomo la mano de Yuka en silencio.",  # 3
    "Su brazo tiembla en el instante en que la toco.",  # 4
    "¡No puede ser!",  # 5
    "No puedo evitar exclamar esto.",  # 6
    "¿No dijiste que no te daba miedo?",  # 7
    "........",  # 8
    "Para sorpresa mía, Yuka no objeta.",  # 9
    "Supongo que aquí ya ni siquiera puede hacerse la valiente.",  # 10
    "En ese momento, Yuka de repente ―no, es repentino, pero también se siente natural, como si fuera una acción completamente normal― toma mi mano.",  # 11
    "Su mano era muy suave.",  # 12
    "Está húmeda de sudor... pero algo tibia...",  # 13
    "... Y tiembla levemente.",  # 14
    "Su mano roza la mía, haciéndome cosquillas en la palma.",  # 15
    "Me doy cuenta, alarmado, de que mi corazón late con violencia.",  # 16
    "La que temblaba no era ella; era yo...",  # 17
    "Llevamos diez minutos tomados de la mano.",  # 18
    "Caminamos y caminamos, pero seguimos sin encontrar el pozo.",  # 19
    "(¿Nos habrán engañado?)",  # 20
    "(Quizá nunca hubo un pozo desde el principio...)",  # 21
    "... Mi duda crece cada vez más.",  # 22
    "Quizá la verdad es que los demás nos sacaron de aquí antes de volver al refugio. A lo mejor ahora mismo están todos relajándose en la sala, viendo la tele.",  # 23
    "Je je je... ¡Se la tragaron completa!",  # 24
    "(Okuhiko diría algo así...)",  # 25
    "Al poco tiempo... las nubes del cielo se abren y la luna vuelve a aparecer.",  # 26
    "La luz de la luna disipa la oscuridad en la que veníamos caminando.",  # 27
    "Gracias a eso, ahora podemos ver claramente lo que hay a nuestro alrededor.",  # 28
    "Cuando mis ojos se acostumbran...",  # 29
    "¡Ah! ¡Aquí está!",  # 30
    "... Yuka empieza a arrastrarme hacia lo que sea que haya descubierto.",  # 31
    "¿L-Lo encontraste...? ¿Encontraste qué?",  # 32
    "¡Esto!",  # 33
    "Yuka se detiene, y frente a ella está nuestro objetivo: el pozo.",  # 34
    "Hace un momento su rostro estaba tieso por el miedo, pero ahora una amplia sonrisa se le estira en la cara.",  # 35
    "Su alegría por encontrar el pozo ha opacado su miedo anterior.",  # 36
    "Bueno, hagámoslo de una vez y volvemos.",  # 37
    "Yuka se agacha y empieza a buscar una piedrita para tallar su nombre en el pozo.",  # 38
    "No encuentro nada con qué grabar...",  # 39
    "Con las manos en las rodillas, Yuka da dos pasos alejándose de mí.",  # 40
    "Empiezo a sentirme inquieto.",  # 41
    "Mi intuición me dice que algo anda mal.",  # 42
    "¿Cómo es que solo el alrededor del pozo quedó tan limpio, si el resto del cementerio está como en ruinas?",  # 43
    "Aunque es un lugar donde no sería raro encontrar una o dos piedras en el suelo, y hay árboles que deberían haber dejado ramas caídas, no se ve ninguna.",  # 44
    "―Un viejo cementerio y un viejo pozo.",  # 45
    "Por alguna razón, recordaba las palabras de Kurumi justo antes de salir...",  # 46
    "“O inocentes 'criminales' a los que arrojaron al fondo de un agujero profundo mientras aún estaban vivos.”",  # 47
    "(¿Un agujero profundo?)",  # 48
    "(¿Podría ser...?)",  # 49
    "Los arbustos se sacuden.",  # 50
    "Yuka se queda congelada.",  # 51
    "Fijamos la mirada en los arbustos mientras escuchamos con cautela.",  # 52
    "Lo que sea, está frente a Yuka.",  # 53
    "Definitivamente hay algo acechando entre los arbustos tan crecidos.",  # 54
    "... Yuka.",  # 55
    "Le susurro con la voz ronca.",  # 56
    "Camina hacia mí... despacio.",  # 57
    "Sin embargo, Yuka está congelada por el miedo.",  # 58
    "La tensión en el aire es como una cuerda tensada al máximo...",  # 59
    "Escalofríos recorren mi espalda...",  # 60
    "¡WAH!!!",  # 61
    "De repente, una cabeza blanca y recién cortada aparece entre los arbustos.",  # 62
    "Yuka, tiesa y todavía encorvada...",  # 63
    "... levanta lentamente la cabeza...",  # 64
    "... y la mira. ¡En ese instante...!",  # 65
    "¡KYAAAAAAAAAAAA!!!",  # 66
    "... Su grito de agonía es desgarrador, como el de alguien que está muriendo.",  # 67
    "Luego se apaga el foco que la cabeza cortada sostenía debajo de la barbilla...",  # 68
    "¿Te asustaste? ¿Te asustaste?",  # 69
    "... y Kurumi lo pregunta con entusiasmo.",  # 70
    "“Un poco.”",  # 71
    "“No soy una niña, ¿sabes?”",  # 72
    "Un poco...",  # 73
    "Decido fingir que me sorprendí un poco, después de ver lo feliz que estaba Kurumi.",  # 74
    "Por supuesto, ya tenía la corazonada de que esto iba a pasar...",  # 75
    "Yo estoy bien, pero creo que Yuka se ensució...",  # 76
    "Echo un vistazo hacia Yuka.",  # 77
    "Ahora mismo está de pie, completamente inmóvil, en estado de shock, como un ciervo ante los faros.",  # 78
    "Ya me imaginaba que algo así iba a pasar.",  # 79
    "No soy un niño, así que no hay forma de que trucos tan gastados funcionen conmigo.",  # 80
    "Le digo esto a Kurumi.",  # 81
    "Sin embargo, del rabillo del ojo veo a Yuka completamente inmóvil.",  # 82
    "Bueno, eso ya no puedo decirlo de ella.",  # 83
    "Añado.",  # 84
    "¡Jeje♪ ¡Perdón, Yuka-san!",  # 85
    "... Ku... Kurumi... chan...",  # 86
    "... Po... ¿por qué... está... Kurumi... chan...?",  # 87
    "Parece que todavía no entiende qué está pasando.",  # 88
    "¡Ah!",  # 89
    "Por fin ha vuelto en sí...",  # 90
    "¡K-Kurumi-chan! ¡R-Rápido, tenemos que salir de aquí!",  # 91
    "¿Eh?",  # 92
    "¡H-H-H-Hay una cabeza poseída!",  # 93
    "Creo que hablé demasiado pronto...",  # 94
    "¡Kyahahahahahahaha♪! ¡Ya ves, Yuka-san, eres la más grande!",  # 95
    "Kurumi está encantada por haber asustado tanto a Yuka.",  # 96
    "―¡Sin embargo!!",  # 97
    "Por alguna razón, los arbustos se mueven de nuevo...",  # 98
    "El sonido viene de un lugar distinto a donde se escondía Kurumi.",  # 99
    "... Jaja, ya veo. ¿Quién es tu cómplice?",  # 100
    "La primera vez fue para tu entrada, así que esta... ¿debe ser tu socio?",  # 101
    "¿Eh...?",  # 102
    "Kurumi murmura esto y va negando con la cabeza lentamente.",  # 103
    "¿Y-Yo estoy equivocado? ... Entonces, ¿qué fue ese sonido?",  # 104
    "¡Oye, qué estás diciendo, Makoto!?",  # 105
    "¿No lo viste hace un rato!? ¿Esa cabeza poseída!?",  # 106
    "Por ahora, dejaré de lado a Yuka...",  # 107
    "Oye, Kurumi... ¿puedo preguntarte una cosa?",  # 108
    "¿?",  # 109
    "Kurumi... ¿te has estado escondiendo aquí desde que empezó la prueba de valor?",  # 110
    "S-Sí. Así es.",  # 111
    "Entonces no nos estabas siguiendo, ¿verdad...?",  # 112
    "E-Ella nunca hizo eso.",  # 113
    "Kurumi estuvo aquí todo este tiempo.",  # 114
    "Se ha quedado pálida como la muerte.",  # 115
    "Por su expresión, no parece que esté mintiendo.",  # 116
    "Cuando Yuka escucha esto, sus labios se vuelven blancos de nuevo, y sus hombros delgados empiezan a temblar lentamente.",  # 117
    "Sus ojos se abren de par en par y luce tan aterrada que parece que romperá a llorar en cualquier momento.",  # 118
    "Las hojas se sacuden con violencia.",  # 119
    "Todos adoptamos de inmediato una postura de guardia.",  # 120
    "Trago saliva e intento enfocar la mirada en la oscuridad...",  # 121
    "Al poco rato...",  # 122
    "... Una cabeza pequeña asoma desde la base de los arbustos.",  # 123
    "... Está cubierta de pelo.",  # 124
    "... ¿Pelo?",  # 125
    "........",  # 126
    "........",  # 127
    "........",  # 128
    "E-Es un perro...",  # 129
    "¡Qué lindo♪",  # 130
    "¡Es un cachorro, un cachorro!",  # 131
    "Kurumi grita con alegría.",  # 132
    "El cachorro, sin embargo...",  # 133
    "... ladra una vez y luego huye de vuelta a los arbustos.",  # 134
    "¡Ay, hey! ¡Espera!",  # 135
    "Kurumi corre tras él y de repente desaparece entre los arbustos.",  # 136
    "A Yuka y a mí nos dejan atrás, y escuchamos, aturdidos, cómo el sonido de los dos se aleja cada vez más.",  # 137
    "¿Por qué había... un cachorro justo en este lugar?",  # 138
    "........",  # 139
    "¿Q-Qué...? ¿Yuka?",  # 140
    "........",  # 141
    "¡Oye!",  # 142
    "Agito la mano frente a Yuka.",  # 143
    "La agito tres veces más, pero ni siquiera parpadea.",  # 144
    "C-C-C-C-C-C-C...",  # 145
    "Ca-ca-cabeza, cabeza, cabeza...",  # 146
    "No hay remedio... está completamente perdida...",  # 147
    "Una cabeza... dos cabezas...",  # 148
    "Aaah... Vaya, vaya...",  # 149
    "―Después de eso, arrastro a Yuka de vuelta al refugio mientras ella sigue divagando sin sentido, como un oficinista de mediana edad completamente ebrio...",  # 150
]

raw = open(PATH, "rb").read()
bom = raw.startswith(b"\xef\xbb\xbf")
txt = raw.decode("utf-8-sig")
lines = txt.split("\n")

idx = 0          # contador global de placeholders
escritos = 0
for i, l in enumerate(lines):
    if l.rstrip("\r") == "ES PLACEHOLDER":
        idx += 1
        if START <= idx < START + len(ES):
            suffix = "\r" if l.endswith("\r") else ""
            lines[i] = ES[idx - START] + suffix
            escritos += 1

if escritos != len(ES):
    print("ERROR: %d escritos, %d traducciones" % (escritos, len(ES))); sys.exit(1)

data = "\n".join(lines).encode("utf-8")
if bom:
    data = b"\xef\xbb\xbf" + data
open(PATH, "wb").write(data)
print("OK: %d lineas ES escritas (bloques %d-%d)" % (escritos, START, START + len(ES) - 1))
