# -*- coding: utf-8 -*-
"""Plantilla de aplicacion POR LOTE: reemplaza los placeholders de los bloques
globales [START, START+len(ES)-1] del capitulo indicado. No toca el resto."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D3N_2.txt"
START = 301   # numero de bloque global del primer item de ES

ES = [
    "Igual que yo, Izumi-san sacó piedra.",  # 1
    "Bueno entonces, es hora de otra ronda donde Okkun, Yuka-san y Haruka-san solo pueden usar piedra o papel, ¿ok?",  # 2
    "Izumi-san sacó papel, y Okuhiko también sacó papel...",  # 3
    "Igual que yo, Yuka sacó piedra.",  # 4
    "Bueno entonces, es hora de otra ronda para Haruka-san, Okkun y Onee-chan.",  # 5
    "... ¡Ya!",  # 6
    "Todos abren la mano al mismo tiempo.",  # 7
    "Fiel a su palabra, Haruka abre la palma que tenía extendida y muestra papel.",  # 8
    "Cuando yo muestro tijera, Haruka me lanza una mirada algo solitaria.",  # 9
    "(Siento un poco de pena por rechazarla...)",  # 10
    "Aunque me siento un poco culpable, evito su mirada y reviso las manos de los demás.",  # 11
    "Yuka sacó piedra, Okuhiko sacó piedra...",  # 12
    "Igual que yo, Izumi-san también sacó tijera.",  # 13
    "Bueno entonces, es hora de otra ronda donde Okkun, Yuka-san y Haruka-san solo pueden usar piedra o papel, ¿ok?",  # 14
    "Izumi-san sacó papel, y Okuhiko también sacó papel...",  # 15
    "Igual que yo, Yuka sacó tijera.",  # 16
    "Bueno entonces, es hora de otra ronda para Haruka-san, Okkun y Onee-chan.",  # 17
    "... ¡Ya!",  # 18
    "Todos abren la mano al mismo tiempo.",  # 19
    "Yo saqué papel, Yuka sacó piedra, Izumi-san sacó piedra y Okuhiko también sacó piedra...",  # 20
    "... Tal como lo había planeado antes, Haruka muestra papel.",  # 21
    "Ah... Por ahora, una pareja ya está decidida: Haruka-san y Onii-chan.",  # 22
    "Haruka me mira y forma con los labios un \"gracias\" silencioso.",  # 23
    "Bueno entonces, esta vez Yuka-san, Okkun y Onee-chan solo pueden usar piedra o papel, ¿ok?",  # 24
    "¿Eh? ¿Por qué? ¿No podemos simplemente formar un grupo de tres?",  # 25
    "¡Bzzt Bzzt! ¡Equivocadón!",  # 26
    "Según el Reglamento del Club de Conciencia del Valor de Japón, edición de este año... “Durante una Prueba de Valor solo puede haber grupos de uno o dos”... así es.",  # 27
    "E-Eso tiene que ser una broma...",  # 28
    "¡Preparados, listos! ¡Piedra, papel, tijera...",  # 29
    "Ya...",  # 30
    "... Maldita sea, ¿por qué elegí ese!?",  # 31
    "Cuando asomo rápidamente la vista al círculo de tres manos, veo que mientras Okuhiko eligió piedra, las otras dos eligieron papel.",  # 32
    "Así que, en conclusión, ya tenemos nuestras parejas. Kurumi ahora explicará el resto de las reglas♪",  # 33
    "Okuhiko se sienta con desánimo en una tumba cercana...",  # 34
    "Yuka parece aliviada, como si dijera \"Me alegro tanto de no estar sola.\" Respira hondo y suspira...",  # 35
    "Yuka parece aliviada, como si dijera \"Me alegro tanto de no estar sola.\" Respira hondo y suspira...",  # 36
    "Yuka parece aliviada, como si dijera \"Me alegro tanto de no estar sola.\" Respira hondo y suspira...",  # 37
    "Kurumi expone las reglas.",  # 38
    "“En algún lugar de este cementerio hay un pozo viejo. Dos de ustedes se unirán para buscarlo.”",  # 39
    "“Si lo encuentran, firmen sus nombres en la pared del pozo con una piedrita como prueba.”",  # 40
    "“Si logran hacerlo, pueden regresar al punto de partida.”",  # 41
    "Se decidió que jugaríamos a piedra, papel o tijera para elegir a un representante que decidiera qué pareja iba primero.",  # 42
    "También decidirían cuándo parte la siguiente pareja, diez minutos después de la primera.",  # 43
    "Por cierto, yo gané la partida.",  # 44
    "Cuando escuché que podía elegir el orden que quisiera, elegí ir primero de inmediato, porque quería terminar con esto cuanto antes.",  # 45
    "Aunque ahora que lo pienso, en realidad no importa mucho si voy primero o al final...",  # 46
    "Yuka, por otro lado, opina distinto...",  # 47
    "¡¿Qué te poseyó para hacernos ir primero!?",  # 48
    "... No está bromando, está en serio enfadada.",  # 49
    "Bueno, ¿habrías preferido ir al final?",  # 50
    "¡Eso es impensable! Normalmente elegirías ir al medio, ¿verdad!?",  # 51
    "Ay... Fui una idiota al aliarme contigo, Makoto...",  # 52
    "Oye, oye, ¿y un poco de gratitud?",  # 53
    "Si yo hubiera elegido papel, habrías terminado vagando por este cementerio completamente sola, ¿no?",  # 54
    "Si yo pudiera elegir, preferiría estar sola y en el medio...",  # 55
    "... Ay, por favor... Escúchate.",  # 56
    "¿Eh? ¿Estás... tienes miedo?",  # 57
    "¡N-No p-p-puede ser que yo t-tenga m-miedo!",  # 58
    "Su tono contradice por completo sus palabras...",  # 59
    "¿Cuánto tiempo llevamos caminando?",  # 60
    "Hemos tomado incontables curvas y hace rato ya perdimos de vista a los demás.",  # 61
    "Es difícil encontrar el pozo en esta oscuridad.",  # 62
    "Y yo que pensaba que esto iba a ser fácil...",  # 63
    "―De repente, se oye el sonido de hojas crujiendo entre los arbustos de las tumbas.",  # 64
    "Y-Ya... Makoto... ¿Escuchaste... algo hace un momento?",  # 65
    "Probablemente sea solo el viento.",  # 66
    "¿C-Crees eso?",  # 67
    "¡E-Escucha! ¡De verdad hay algo aquí!",  # 68
    "Está bien.",  # 69
    "¡NO está bien!",  # 70
    "........",  # 71
    "........",  # 72
    "........",  # 73
    "Y-Ya... ¿por qué no dices nada?",  # 74
    "“¿Por qué”...? ¿Es este el momento de platicar?",  # 75
    "¡No me ignores así!",  # 76
    "¿Eh?",  # 77
    "¡Di algo!",  # 78
    "¿Algo...? ¿Como qué?",  # 79
    "¡Cualquier cosa sirve! No importa, ¡solo habla de algo alegre!",  # 80
    "¿Algo alegre, eh...?",  # 81
    "Habla de la última idol.",  # 82
    "Habla de un rumor de la universidad.",  # 83
    "¡Ah, ya sé!",  # 84
    "Hace poco hubo una idol que se ahorcó en su propio departamento... mmm, ¿cómo se llamaba otra vez...",  # 85
    "¡Ah, ya sé!",  # 86
    "Hace poco escuché que hubo un estudiante de nuestra universidad que se ahorcó en el auditorio... mmm, ¿de qué departamento era otra vez...",  # 87
    "P-Perdón. Mejor no hables.",  # 88
    "¿Qué? ¿No querías que lo hiciera?",  # 89
    "¡Está bien, solo cállate!",  # 90
    "........",  # 91
    "........",  # 92
    "........",  # 93
    "¡No lo soporto! ¡Háblame!",  # 94
    "T-Tú...",  # 95
    "P-Pero, ¿podrías hablar de otra cosa?",  # 96
    "No tengo otras historias.",  # 97
    "Bueno entonces... ¿podrías cantar una canción?",  # 98
    "¿Una canción?",  # 99
    "¿Crees que puedas cantar algo alegre?",  # 100
    "Una canción alegre...",  # 101
    "“Réquiem para la Parca”.",  # 102
    "“Me encantan las muñecas♪”",  # 103
    "Sangre fresca goteando en el crepúsculo〜♪",  # 104
    "Te cortará la cabeza con su guadaña〜♪",  # 105
    "Me encantan las muñecas, papapaya-♪",  # 106
    "Mi muñeco de paja favorito-♪ Con un mazo en una mano y clavos en la otra-♪",  # 107
    "Maldecerá al tipo que más odio-♪ Intentaré matarlo con esa maldición-♪",  # 108
    "¿¿C-Cómo fue eso alegre!?",  # 109
    "¡Idiota! ¡Si hubieras escuchado todo, habrías sabido que se pone más alegre después!",  # 110
    "¡Basta!",  # 111
    "Ay... Por favor...",  # 112
    "Yuka deja escapar un suspiro de cansancio.",  # 113
    "Miro mi reloj y descubro que ya pasan las 9:00.",  # 114
    "Todos ya se han ido a buscar el pozo.",  # 115
    "Si eso es cierto, ¿por qué no puedo escuchar sus voces ni sus pasos?",  # 116
    "Es posible que ya hayan llegado a la meta.",  # 117
    "Kurumi e Izumi-san probablemente sepan dónde está el pozo...",  # 118
    "Si ese es el caso, probablemente vamos en dirección equivocada.",  # 119
    "Oye, ¿Yuka? ¿Por qué no regresamos al punto de partida?",  # 120
    "?",  # 121
    "Creo que vamos por el camino equivocado... El pozo puede estar en otra dirección...",  # 122
    "S-Sí... De acuerdo...",  # 123
    "Así que regresamos por donde veníamos.",  # 124
    "En realidad, como dimos tantas curvas, no puedo saber con certeza si vamos por el camino correcto.",  # 125
    "(No estamos... perdidos, ¿verdad?)",  # 126
    "Aunque esta Prueba de Valor no me asusta como a Yuka, no es que no me sienta desanimado por este giro de los acontecimientos.",  # 127
    "Las nubes persistentes cubren lentamente la luna.",  # 128
    "Antes de que me dé cuenta, la oscuridad a mi alrededor se ha vuelto más espesa...",  # 129
    "―Y, en ese momento!",  # 130
    "Una vez más, oigo algo moviéndose en el pasto.",  # 131
    "¿O-Otra vez...?",  # 132
    "S-Sí...",  # 133
    "¿Oye? ¿No sientes que... desde hace rato... alguien nos ha estado siguiendo?",  # 134
    "¿Siguiéndonos?",  # 135
    "Siento que alguien... nos está observando...",  # 136
    "........",  # 137
    "No puedo simplemente tomarme a broma lo que dijo.",  # 138
    "De hecho siento que un par de ojos misteriosos y fríos nos espían desde los arbustos a la sombra de las tumbas.",  # 139
    "... De repente, una brisa húmeda acaricia suavemente la nuca.",  # 140
    "Es como el suspiro tibio de una persona viva.",  # 141
    "¿Y-Ya... Makoto?",  # 142
    "E-Ehm, ¿puedo hacerte una pregunta?",  # 143
    "?",  # 144
    "¿Podrías... tomar mi mano?",  # 145
    "¿Eh?",  # 146
    "No es que quiera decir nada con esto, pero...",  # 147
    "Le extiendo la mano en silencio.",  # 148
    "Tomo la mano de Yuka en silencio.",  # 149
    "Rechazo.",  # 150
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
