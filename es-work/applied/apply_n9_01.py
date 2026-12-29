# -*- coding: utf-8 -*-
"""Lote 1 de L1D3N_3 (bloques 1-130). Aplicar en orden: 01, 02, 03."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D3N_3.txt"
START = 1   # numero de bloque global del primer item de ES

ES = [
    "En medio del silencioso y quieto bosque, lo único que se oye son nuestros propios pasos en este paseo nocturno.",  # 1
    "Caminamos de vuelta a la cabaña, con Izumi-san al frente.",  # 2
    "Uf, ya sudé un montón...",  # 3
    "Yuka frunce el ceño mientras pellizca la ropa, que se le ha pegado al cuerpo.",  # 4
    "Tienes toda la razón...",  # 5
    "Okuhiko asiente con simpatía ante sus palabras. Su rostro se ve un poco pálido.",  # 6
    "¿Se debe a la tenue luz de luna que se derrama desde el cielo,",  # 7
    "o a ese miedo que sentía hace un rato...? Bueno, da igual.",  # 8
    "........",  # 9
    "Solo Haruka no dice nada.",  # 10
    "Camina detrás de la callada Izumi-san con una expresión serena.",  # 11
    "Cuando volvamos, nos damos una ducha, ¿sale?",  # 12
    "Le propongo esto a mis compañeros del Campamento de Seminario.",  # 13
    "Yuka y Okuhiko asienten como diciendo “obvio”.",  # 14
    "¡Ah! ¡Kurumi también, Kurumi también〜",  # 15
    "Kurumi, que camina al lado de Haruka, se pone de buen ánimo al oírnos.",  # 16
    "Ah, cierto. Cerca hay un manantial al aire libre.",  # 17
    "... Como si lo hubiera estado esperando, Izumi-san se da la vuelta de golpe para avisarnos.",  # 18
    "Como iba al frente del grupo, Haruka y Kurumi, que caminaban justo detrás, chocan con la cara contra el pecho de Izumi.",  # 19
    "¡Ya〜, Onee-chan! ¡No te pares de golpe así〜",  # 20
    "........",  # 21
    "Como era de esperarse, Kurumi regaña a Izumi-san.",  # 22
    "Haruka, mientras se sostiene la nariz, lanza en silencio a Izumi-san una mirada acusadora.",  # 23
    "Izumi-san se disculpa apresuradamente, aunque su mente sigue claramente en el manantial. Nos mira con una cara que dice: “¿Se animan?”",  # 24
    "¿Eh? ¿De verdad!? Oigan, ¡vamos todos a meternos!",  # 25
    "Yuka se emociona de lo lindo.",  # 26
    "Okuhiko y yo asentimos como diciendo “suena bien”.",  # 27
    "Haruka no responde, pero parece que no tiene ninguna objeción en particular.",  # 28
    "........",  # 29
    "Sin embargo, Kurumi baja la cabeza en silencio, con toda la energía que tenía hace un rato de repente desaparecida.",  # 30
    "Kurumi... ¿tú también estás bien?",  # 31
    "Hizo la pregunta como para asegurarse de que Kurumi estaba lista para que comenzara un solemne ritual.",  # 32
    "Izumi-san mira a Kurumi con cierta inquietud.",  # 33
    "Tras un instante, Kurumi asiente a Izumi-san con una dulce sonrisa.",  # 34
    "Al ver eso, la expresión de Izumi-san se relaja de golpe y asiente a su vez.",  # 35
    "??",  # 36
    "Por cierto...",  # 37
    "El baño es mixto...",  # 38
    "¡¿Qué!?",  # 39
    "Al oír eso, el rostro de Okuhiko parece iluminarse.",  # 40
    "Le lanza una rápida mirada de reojo a Haruka... o eso me pareció, ¿o será solo mi imaginación?",  # 41
    "Eso es... Digan lo que quieran, pero ¿no les parece un poco demasiado peligroso?",  # 42
    "Mirando a Okuhiko, me entra cierta renuencia.",  # 43
    "Sería como lanzar ovejas frente a un lobo...",  # 44
    "Mmm... Bueno, aquí hay hombres y mujeres... ¿De verdad será demasiado peligroso?",  # 45
    "Izumi-san se cruza de brazos con cara de preocupación tras oír mi punto.",  # 46
    "Si entramos alternando hombres y mujeres, ¡no hay ningún problema♪",  # 47
    "Sin embargo, Yuka lo declara con calma, como si el asunto no le importara en absoluto.",  # 48
    "... ¡Tch!",  # 49
    "Okuhiko chasquea la lengua.",  # 50
    "... Parece que mis temores no eran imaginación, después de todo.",  # 51
    "Sin embargo, en un rincón de mi mente pienso que, aunque me alivia, también me habría gustado que entráramos juntos...",  # 52
    "Supongo que al final soy un hombre normal...",  # 53
    "No, no, así no. ¡No hay garantía de que Onii-chan y Okkun no intenten espiar!",  # 54
    "Kurumi parece dar por hecho que vamos a espiar sin falta.",  # 55
    "No confía mucho en nosotros, ¿eh...",  # 56
    "Ahora que lo mencionas, ese manantial tiene una cerca, pero está totalmente hecha trizas...",  # 57
    "Mmm... Entonces, ¿qué tal si entramos con traje de baño?",  # 58
    "Podemos regresar a por nuestros trajes de baño. Así, cuando nos cambiemos, no habrá que preocuparse por que nos espíen.",  # 59
    "¡Oh! Es una gran idea, Yuka-chan♪",  # 60
    "Je je je... La verdad es que me imaginé que pasaría esto, así que traje mi traje de baño♪",  # 61
    "Ejeje〜♪",  # 62
    "Izumi-san esboza una sonrisa pícara.",  # 63
    "Kurumi está ahí sacando la lengua.",  # 64
    "¿Será que las dos tenían esto planeado desde el principio?",  # 65
    "Parece que se divierten viendo nuestras reacciones... Son terribles.",  # 66
    "Bueno, parece que no hará falta buscar nada para atar a Makoto y Okuhiko-kun a un árbol...",  # 67
    "De repente, Yuka suelta una sugerencia absurda.",  # 68
    "O-Oye, tenme piedad...",  # 69
    "C-Creen un poco en nosotros...",  # 70
    "Okuhiko parece que va a llorar.",  # 71
    "Probablemente yo tenga exactamente la misma cara.",  # 72
    "Bueno, eso era una broma...",  # 73
    "Entonces, ¡quedó decidido〜♪",  # 74
    "Cada uno entra a la cabaña, se pone el traje de baño y nos juntamos en 20 minutos en la puerta de adelante.",  # 75
    "Pero Yuka sigue llevando la conversación como si ni siquiera estuviéramos ahí.",  # 76
    "... ¿Eh? Algo huele raro en este intercambio.",  # 77
    "Oye, ¿Yuka? Yo pensaba que...",  # 78
    "¿Mm?",  # 79
    "En situaciones como esta, ¿no suele ser la chica la que se resiste a ir al manantial, mientras el chico es el que convence?",  # 80
    "Ya, ya, no te preocupes por eso.",  # 81
    "Con eso, volvemos a dirigirnos a la cabaña.",  # 82
    "Yuka camina ligera, tarareando una canción.",  # 83
    "Al entrar a la cabaña, cada uno va a su cuarto a cambiarse.",  # 84
    "Por cierto, Izumi-san y Kurumi están usando los cuartos de Yuka y Haruka.",  # 85
    "Justo cuando estaba por entrar a mi cuarto...",  # 86
    "Haruka mira fijamente a Kurumi y dice esto.",  # 87
    "Kurumi... tienes la piel bonita.",  # 88
    "¿Eh...!?",  # 89
    "... ¿Algo pasa, Kurumi-chan?",  # 90
    "N-Nada... no es nada... G-Gracias, Haruka-san...",  # 91
    "...¿?",  # 92
    "Pero es verdad. Kurumi-chan, ¿qué te parece si te lavo la espalda♪",  # 93
    "... En ese instante.",  # 94
    "El rostro de Kurumi se congela de repente.",  # 95
    "Oigo a Izumi-san soltar un pequeño jadeo de sorpresa.",  # 96
    "Ah... D-Disculpa...",  # 97
    "Ahora que lo piensa, Kurumi tiene que ver “Oedo Gatten”.",  # 98
    "¿Eh?",  # 99
    "Yuka abre los ojos como platos.",  # 100
    "Este hecho inesperado también me ha dejado totalmente confundido.",  # 101
    "... ¿Q-Qué pasa? Kuru...",  # 102
    "Ah... ¡Kurumi lo siente de verdad! Tiene que verlo pase lo que pase...",  # 103
    "Ehm... ¡Sí! Si Kurumi no lo ve, no podrá hablar de eso con sus amiguitas.",  # 104
    "Kurumi me interrumpe disculpándose con desesperación.",  # 105
    "...Ya veo. Entonces no se puede hacer nada. Kurumi...",  # 106
    "Con cara triste, Izumi-san le pone una mano en el hombro a Kurumi.",  # 107
    "... Perdón, Onee-chan.",  # 108
    "Parece que Kurumi podría romper a llorar en cualquier momento.",  # 109
    "Izumi-san niega con la cabeza en silencio.",  # 110
    "Como si dijera: “Está bien...”",  # 111
    "Entonces, nosotras vamos al manantial... Kurumi, cuídanos la cabaña.",  # 112
    "Sí...",  # 113
    "... Entonces pensé:",  # 114
    "... Entonces pensé:",  # 115
    "(Al final, una adicta a la tele...)",  # 116
    "(Kurumi... ¿qué pasa?)",  # 117
    "Al final, Kurumi también es una adicta a la tele, ¿eh...?",  # 118
    "Ese pensamiento cruza mi cabeza.",  # 119
    "...%N...%N...",  # 120
    "Tras cambiarnos, todos nos juntamos en la puerta de adelante.",  # 121
    "Entonces, nos vamos, Kurumi-chan♪",  # 122
    "Kurumi nos despide mientras empezamos a caminar hacia el manantial.",  # 123
    "Al principio, Izumi-san no estaba muy entusiasmada,",  # 124
    "pero poco a poco se animó, así que dejé de preocuparme por ella.",  # 125
    "Al poco rato, logramos ver algo parecido a vapor elevarse desde nuestro destino.",  # 126
    "Puedo oler el aroma a azufre mezclado en el aire.",  # 127
    "Huele un poco... feo.",  # 128
    "Makoto, tirando un gas delante de una chica... Eres lo peor.",  # 129
    "¡Idiota! ¡Ese es el olor del manantial, ¿verdad?!",  # 130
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
