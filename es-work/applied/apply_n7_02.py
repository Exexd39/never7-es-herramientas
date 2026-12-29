# -*- coding: utf-8 -*-
"""Plantilla de aplicacion POR LOTE: reemplaza los placeholders de los bloques
globales [START, START+len(ES)-1] del capitulo indicado. No toca el resto."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D3N_2.txt"
START = 151   # numero de bloque global del primer item de ES

ES = [
    "¿Verdad? Y creo que cuando lleguemos, lo más probable es que nos dividamos en parejas con piedra, papel o tijera...",  # 1
    "Claro, quienes sacan la misma mano forman pareja... ¿no es así?",  # 2
    "Sí, así es...",  # 3
    "Entonces... quería consultarte algo.",  # 4
    "¿?",  # 5
    "Makoto-kun, ¿sacarías piedra en el piedra, papel o tijera?",  # 6
    "¿Q-Que!?",  # 7
    "Yo también sacaré piedra, igual que tú.",  # 8
    "Eh...? Espera, ¿me estás diciendo...?",  # 9
    "En otras palabras, si seguimos sacando piedra, Izumi-san y yo terminaremos formando pareja.",  # 10
    "Sí, parece que te diste cuenta.",  # 11
    "........",  # 12
    "No supe qué responder.",  # 13
    "No sabía cuáles eran las verdaderas intenciones de Izumi-san.",  # 14
    "¿Acaso cree que estará más segura si está con un chico?",  # 15
    "O será que...",  # 16
    "¿Que está tomando la iniciativa porque quiere formar pareja conmigo?",  # 17
    "B-Bueno... si no quieres, no hay problema...",  # 18
    "No, no se trata de eso...",  # 19
    "En fin, yo sacaré piedra.",  # 20
    "Makoto-kun... ¿lo vas a pensar?",  # 21
    "Dichas esas palabras, Izumi-san sale trotando detrás de todos.",  # 22
    "E-Está bien...",  # 23
    "Murmuro para mí, desconcertado.",  # 24
    "Siento que se me calienta la cara mientras trato de tranquilizarme...",  # 25
    "Entonces, ¡nos vamos♪",  # 26
    "Solo Kurumi parece estar entusiasmada mientras guía al grupo hacia el bosque.",  # 27
    "Todos la siguen de cerca, como suplicándole que no los deje atrás.",  # 28
    "Justo cuando estoy a punto de entrar al matorral...",  # 29
    "Alguien me da un toque por detrás. Me doy la vuelta y veo que es Haruka.",  # 30
    "Oye, Makoto...",  # 31
    "Yo siempre voy a sacar papel...",  # 32
    "¿Eh?",  # 33
    "No voy a sacar nada más que papel...",  # 34
    "No entiendo muy bien qué intenta decir, pero le asiento con la cabeza como respuesta segura y oportuna.",  # 35
    "El cementerio está a media luz bajo la luna pálida. La mitad de las tumbas cubiertas de musgo están medio derrumbadas o completamente caídas en el suelo.",  # 36
    "El aire es fresco y húmedo, a pesar del clima relativamente cálido que hemos tenido estos últimos días.",  # 37
    "¿Sabían? ¡Todos los que descansan aquí son “muenbotoke”, personas que murieron sin familiares ni amigos que los entierren!",  # 38
    "¿Muen... botoke?",  # 39
    "Sí. Por ejemplo, cadáveres ahogados de identidad desconocida que llegan a la playa, ancianos sin parientes que se ahorcan en el bosque...",  # 40
    "Criminales inocentes tirados al fondo de un pozo profundo mientras aún siguen vivos... A ver, qué más...",  # 41
    "M-Muchas gracias, Kurumi-chan... Con eso... es suficiente...",  # 42
    "En el instante en que escuchamos “cadáveres ahogados de identidad desconocida”, todos instintivamente retrocedemos medio paso.",  # 43
    "Entonces, ¡empecemos ya♪",  # 44
    "Nadie le responde a Kurumi, que parece indiferente a nuestra difícil situación.",  # 45
    "Todos intercambian miradas preocupadas entre sí.",  # 46
    "“¿Ya es demasiado tarde para dar marcha atrás?” ... parece la pregunta que todos nos hacemos.",  # 47
    "Ay, qué miedosos que son todos. No pasa nada...",  # 48
    "¡Aun si por casualidad alguien es poseído por un fantasma, Kurumi te recomendará con un medium famoso!",  # 49
    "La supuesta “tranquilidad” de Kurumi solo nos asusta aún más, y esa claramente era su intención.",  # 50
    "Entonces, pasemos de inmediato a dividir las parejas con piedra, papel o tijera, ¿sale?",  # 51
    "Si dos personas sacan la misma mano, esas dos forman pareja.",  # 52
    "Pero si hay tres, cuatro o cinco personas con la misma mano, tienen que pasar otra ronda.",  # 53
    "¿Entendido?",  # 54
    "Todo va completamente al ritmo de Kurumi...",  # 55
    "Esta ya no es una situación de la que simplemente podamos retirarnos.",  # 56
    "No se puede evitar. Entonces, vamos.",  # 57
    "En ese instante, Yuka y yo entablamos contacto visual.",  # 58
    "¡Listos! ¡Piedra, papel o tijera...",  # 59
    "¡Piedra!",  # 60
    "¡Tijera!",  # 61
    "¡Papel!",  # 62
    "... ¡Ya!",  # 63
    "Todos muestran su mano al mismo tiempo.",  # 64
    "Yo saco piedra, Haruka tijera, Izumi-san tijera, Okuhiko también tijera...",  # 65
    "... Y tal como se había planeado antes, Yuka saca piedra.",  # 66
    "Ah... Por ahora, una pareja ya quedó decidida: Onii-chan y Yuka-san.",  # 67
    "Yuka me mira y pronuncia sin voz un “gracias”.",  # 68
    "Entonces, ahora les toca otra ronda a Haruka-san, Okkun y Onee-chan.",  # 69
    "... ¡Ya!",  # 70
    "Todos muestran su mano al mismo tiempo.",  # 71
    "Fiel a su palabra, Yuka muestra el puño apretado: piedra.",  # 72
    "Cuando yo saco tijera, Yuka pronuncia sin voz un “¿Qué demonios!?”.",  # 73
    "Esquivo de inmediato su mirada fría mientras reviso las manos de los demás.",  # 74
    "Haruka saca piedra y Okuhiko también piedra...",  # 75
    "Y como yo, Izumi-san también saca tijera.",  # 76
    "Entonces, ahora les toca otra ronda a Okkun, Yuka-san y Haruka-san, donde solo pueden usar piedra o papel, ¿sale?",  # 77
    "Izumi-san saca piedra y Okuhiko también piedra...",  # 78
    "Y como yo, Haruka también saca tijera.",  # 79
    "Entonces, esta vez les toca a Yuka-san, Okkun y Onee-chan, donde solo pueden usar piedra o papel, ¿sale?",  # 80
    "... ¡Ya!",  # 81
    "Todos muestran su mano al mismo tiempo.",  # 82
    "Fiel a su palabra, Yuka muestra el puño apretado: piedra.",  # 83
    "Cuando yo saco papel, Yuka pronuncia sin voz un “¿Qué demonios!?”.",  # 84
    "Esquivo de inmediato su mirada fría mientras reviso las manos de los demás.",  # 85
    "Haruka saca piedra y Okuhiko también piedra...",  # 86
    "Y como yo, Izumi-san también saca papel.",  # 87
    "Entonces, ahora les toca otra ronda a Okkun, Yuka-san y Haruka-san, donde solo pueden usar piedra o papel, ¿sale?",  # 88
    "Izumi-san saca piedra y Okuhiko también piedra...",  # 89
    "Y como yo, Haruka también saca papel.",  # 90
    "Entonces, esta vez les toca a Yuka-san, Okkun y Onee-chan, donde solo pueden usar piedra o papel, ¿sale?",  # 91
    "En ese instante, Kurumi y yo entablamos contacto visual.",  # 92
    "Tal como lo habíamos planeado antes, nos disponemos a sacar piedra.",  # 93
    "¡Listos! ¡Piedra, papel o tijera...",  # 94
    "... ¡Ya!",  # 95
    "Todos muestran su mano al mismo tiempo.",  # 96
    "Yo saco piedra, Haruka tijera, Yuka también tijera, Izumi-san papel y Okuhiko también papel...",  # 97
    "... Como era de esperarse, Kurumi saca piedra.",  # 98
    "Ah... Por ahora, las parejas son Haruka-san y Yuka-san, Onii-chan y Kurumi, y Onee-chan y Okkun.",  # 99
    "Kurumi me mira y pronuncia sin voz un “gracias”.",  # 100
    "¡Vamos a dar lo mejor, Haruka!",  # 101
    "S-Sí...",  # 102
    "Y en ese instante, Izumi-san y yo entablamos contacto visual.",  # 103
    "¡Listos! ¡Piedra, papel o tijera...",  # 104
    "¡Piedra!",  # 105
    "¡Tijera!",  # 106
    "¡Papel!",  # 107
    "... ¡Ya!",  # 108
    "Todos muestran su mano al mismo tiempo.",  # 109
    "Yo saco piedra, Haruka papel, Yuka papel y Okuhiko también papel...",  # 110
    "... Tal como lo había planeado antes, Izumi-san saca piedra.",  # 111
    "Ah... Por ahora, una pareja ya quedó decidida: Onee-chan y Onii-chan.",  # 112
    "Izumi-san me mira y pronuncia sin voz un “gracias”.",  # 113
    "Entonces, ahora les toca otra ronda a Okkun, Yuka-san y Haruka-san.",  # 114
    "... ¡Ya!",  # 115
    "Todos muestran su mano al mismo tiempo.",  # 116
    "Fiel a su palabra, Izumi-san muestra el puño apretado: piedra.",  # 117
    "Cuando yo saco tijera, Izumi-san me lanza una mirada algo desanimada.",  # 118
    "(Siento un poco mal por rechazarla...)",  # 119
    "Aunque siento un poco de culpa, evito su mirada y reviso las manos de los demás.",  # 120
    "Haruka saca piedra y Okuhiko también piedra...",  # 121
    "Y como yo, Yuka saca tijera.",  # 122
    "Entonces, ahora les toca otra ronda a Haruka-san, Okkun y Onee-chan.",  # 123
    "Yuka saca piedra y Okuhiko también piedra...",  # 124
    "Y como yo, Haruka también saca tijera.",  # 125
    "Entonces, esta vez les toca a Yuka-san, Okkun y Onee-chan, donde solo pueden usar piedra o papel, ¿sale?",  # 126
    "... ¡Ya!",  # 127
    "Todos muestran su mano al mismo tiempo.",  # 128
    "Fiel a su palabra, Izumi-san muestra el puño apretado: piedra.",  # 129
    "Cuando yo saco tijera, Izumi-san me lanza una mirada algo desanimada.",  # 130
    "(Siento un poco mal por rechazarla...)",  # 131
    "Aunque siento un poco de culpa, evito su mirada y reviso las manos de los demás.",  # 132
    "Haruka saca piedra y Okuhiko también piedra...",  # 133
    "Y como yo, Yuka saca papel.",  # 134
    "Entonces, ahora les toca otra ronda a Haruka-san, Okkun y Onee-chan.",  # 135
    "Yuka saca piedra, Okuhiko piedra...",  # 136
    "Y como yo, Haruka también saca papel.",  # 137
    "Entonces, esta vez les toca a Yuka-san, Okkun y Onee-chan, donde solo pueden usar piedra o papel, ¿sale?",  # 138
    "En ese instante, Haruka y yo entablamos contacto visual.",  # 139
    "¡Listos! ¡Piedra, papel o tijera...",  # 140
    "¡Piedra!",  # 141
    "¡Tijera!",  # 142
    "¡Papel!",  # 143
    "... ¡Ya!",  # 144
    "Todos muestran su mano al mismo tiempo.",  # 145
    "Fiel a su palabra, Haruka extiende la palma abierta: papel.",  # 146
    "Cuando yo saco piedra, Haruka me lanza una mirada algo solitaria.",  # 147
    "(Siento un poco mal por rechazarla...)",  # 148
    "Aunque siento un poco de culpa, evito su mirada y reviso las manos de los demás.",  # 149
    "Yuka saca papel y Okuhiko también papel...",  # 150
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
