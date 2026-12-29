# -*- coding: utf-8 -*-
"""Plantilla de aplicacion POR LOTE: reemplaza los placeholders de los bloques
globales [START, START+len(ES)-1] del capitulo indicado. No toca el resto."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D3N_2.txt"
START = 1   # numero de bloque global del primer item de ES

ES = [
    "El camino hacia el cementerio parece que va hacia el oeste desde aquí.",  # 1
    "Bueno, lo llamo “camino”, pero dudo que se pueda llamar así.",  # 2
    "Hasta que Kurumi nos habló de su existencia, pensé que solo era parte del matorral.",  # 3
    "¿De verdad hay algo así como un cementerio al otro extremo de eso?",  # 4
    "Si de verdad existe, es casi seguro que podría ser un lugar peligroso.",  # 5
    "Todos parecían tan entusiasmados y emocionados hasta ahora, pero eso se cambió por nervios y ansiedad.",  # 6
    "Solo Kurumi parece estar entusiasmada mientras guía al grupo hacia el bosque.",  # 7
    "Todos la siguen muy de cerca, como si tuvieran miedo de algún horror desconocido escondido en los arbustos.",  # 8
    "Justo cuando estaba a punto de entrar al matorral...",  # 9
    "¡Ah! ¡Espera!",  # 10
    "... De repente, nuestra valiente líder Kurumi se detiene.",  # 11
    "Parece que todos estaban a punto de caer uno tras otro, pero logran recuperar el equilibrio.",  # 12
    "Q-Qué... ¿de qué se trataba eso, Kurumi-chan!?",  # 13
    "Perdón, perdón...",  # 14
    "Verán, parece que Kurumi olvidó algo en la cabaña.",  # 15
    "¿Olvidó algo?",  # 16
    "Sí. Así que sigan adelante, ¡chicos!",  # 17
    "“S-Sigan ustedes”... dices eso, pero... ¿Quién... va a dirigirnos...?",  # 18
    "Supongo que yo puedo.",  # 19
    "¡De ninguna manera! ¡Onii-chan, vas a ir con Kurumi a buscar lo que olvidó!",  # 20
    "Parece que no me va a dejar opinar sobre esto...",  # 21
    "Está bien. A excepción de Onii-chan, aquí sigue habiendo una persona lo suficientemente confiable, ¿verdad!?",  # 22
    "...?",  # 23
    "¿Los protegerás a todos, Okkun?",  # 24
    "¡¿Y-Y-Y-YO!?",  # 25
    "Eres un chico, así que es lo natural, ¿verdad?",  # 26
    "........",  # 27
    "Al final, Okuhiko guía al grupo por el bosque mientras se queja en voz alta...",  # 28
    "Kurumi y yo hemos vuelto a la cabaña.",  # 29
    "Kurumi parece tratar de contener una sonrisa traviesa. ¿Qué trama...?",  # 30
    "Oye, Kurumi, ¿qué olvidaste?",  # 31
    "Kurumi mintió♪",  # 32
    "¿Qué?",  # 33
    "Kurumi mintió sobre haber olvidado algo♪",  # 34
    "E-Entonces, ¿por qué nos hiciste volver aquí?",  # 35
    "Je je je je je...",  # 36
    "?",  # 37
    "Jajajajajaja...",  # 38
    "Ya, me voy.",  # 39
    "¡Espera!",  # 40
    "Kurumi agarra firmemente mi brazo y me jala de vuelta.",  # 41
    "Ahora que estamos a solas, Kurumi te informará rápidamente sobre los detalles de nuestra estrategia.",  # 42
    "¿Estrategia?",  # 43
    "¡Correcto, estrategia!",  # 44
    "¿Sabías que hay dos maneras de disfrutar una Prueba de Valor?",  # 45
    "No, no lo sabía.",  # 46
    "¿Eh? ¿En serio?",  # 47
    "Uno: trata de asustarte todo lo que quieras.",  # 48
    "Dos: asusta a los demás todo lo que quieras.",  # 49
    "Oh, ya entendí.",  # 50
    "¿Verdad? Y pues, Kurumi pensaba que le gustaría disfrutarlo al máximo probando el segundo método.",  # 51
    "¿Quieres asustar a los demás?",  # 52
    "Exacto. Pero para que la misión funcione, Kurumi necesita una cómplice.",  # 53
    "Y para ese papel, ¿me elegiste... a mí?",  # 54
    "¡Exacto!",  # 55
    "Hmm...",  # 56
    "Por lo tanto, Kurumi dedujo que el paso uno de la operación es que tú y ella se conviertan en pareja.",  # 57
    "¿Una pareja?",  # 58
    "¡Correcto! En las Pruebas de Valor, por lo general la regla es formar parejas de dos, ¿verdad?",  # 59
    "Bueno, eso es verdad.",  # 60
    "Por eso, cuando llegue el momento, Kurumi sugerirá: “¡Intentemos dividirnos en parejas con Piedra-Papel-Tijeras!”...",  # 61
    "Si hacemos eso y te toca “Piedra, Papel, Tijeras”... usa piedra, ¿sale?",  # 62
    "¿Eh?",  # 63
    "Porque Kurumi también va a usar piedra.",  # 64
    "Ah, ya vi... Si hacemos eso, quiere decir que mientras sigamos usando piedra, sin importar cuántas rondas hagamos, tú y yo terminaremos siendo pareja, ¿no?",  # 65
    "¿Bien? ¿No te parece una buena idea?",  # 66
    "Llamarlo una buena idea es irse un poco lejos, pero es bastante sólido...",  # 67
    "Y entonces, ¿cuál es el paso dos?",  # 68
    "B-Bueno...",  # 69
    "Kurumi lo improvisará cuando lleguemos allá.",  # 70
    "Vaya plan... ya te quedaste sin ideas.",  # 71
    "Pero tenemos que ir, porque Kurumi no sabe qué tipo de utilería hay tirada por ahí.",  # 72
    "¿“Utilería”...?",  # 73
    "Bueno, da igual. Entendido. ¿Entonces lo vas a pensar?",  # 74
    "Sí. Espera un plan asombroso♪",  # 75
    "Tras decir esas palabras, vuelvo a abrirme paso a la fuerza por el matorral.",  # 76
    "E-Espera〜",  # 77
    "Kurumi me sigue a trote justo detrás de mí.",  # 78
    "Los demás ya se adelantaron tanto que ya no podemos verlos.",  # 79
    "¡Tarán♪",  # 80
    "Muy bien, ya que estamos aquí, Kurumi explicará las reglas.",  # 81
    "Por alguna razón, Kurumi parece estar muy impaciente.",  # 82
    "Da la sensación de que solo quiere apurarse y comenzar.",  # 83
    "Según el Reglamento Oficial de la Primera Edición del Club de Promoción de la Prueba de Valor de Japón... “Una Prueba de Valor es una competencia que se realiza en un lugar aterrador para poner a prueba el coraje de uno.”",  # 84
    "Esta vez, el “lugar aterrador” elegido es un viejo pozo en el cementerio♪",  # 85
    "¡El juez que verá si llegan allá o no, un árbitro oficial designado por el Club de Promoción de la Prueba de Valor de Japón, es nadie menos que yo, Kurumi!",  # 86
    "Oye, oye, entonces no participas, Kurumi?",  # 87
    "¡Eso no es cierto! Desde el inicio ella será quien juzgue los resultados de la competencia!",  # 88
    "Eso es injusto, ¿verdad?",  # 89
    "Pero Kurumi siempre va, así que para ella no da miedo en absoluto♪",  # 90
    "Bueno, eso es verdad.",  # 91
    "Además, daría más miedo que uno de ustedes espere allá solo, ¿saben?",  # 92
    "Eso también es verdad. Entonces, te lo dejamos, Kurumi-chan.",  # 93
    "De acuerdo.",  # 94
    "........",  # 95
    "Ay, ¿tienes que ser tan egoísta...?",  # 96
    "Entonces, ¡vámonos〜♪",  # 97
    "Solo Kurumi parece estar entusiasmada mientras guía al grupo hacia el bosque.",  # 98
    "Todos la siguen muy de cerca, como suplicándole que no los deje atrás.",  # 99
    "Justo cuando estaba a punto de pisar el matorral...",  # 100
    "E-Ey... Makoto...",  # 101
    "... Me doy la vuelta cuando alguien detrás de mí me llama de repente.",  # 102
    "Yuka... Eh, pensé que ibas delante de mí...",  # 103
    "Ajá, ¿perdiste los nervios?",  # 104
    "N-No, de ninguna manera... eso no...",  # 105
    "Entonces... ¿qué es?",  # 106
    "S-Sí... ¿E-Eh?",  # 107
    "¿Qué?",  # 108
    "Así que de verdad vamos a hacer esta... Prueba de Valor?",  # 109
    "Sí.",  # 110
    "Y... en una Prueba de Valor... la gente suele formar parejas... ¿verdad?",  # 111
    "Bueno, así es como se hace normalmente.",  # 112
    "P-Pero, ¿sabes qué? Estaba pensando un poco...",  # 113
    "?",  # 114
    "Somos... seis... ¿verdad?",  # 115
    "Y como Kurumi-chan será la jueza, eso significa que en realidad somos cinco, ¿verdad?",  # 116
    "Cinco personas... eso es un número impar, ¿no?",  # 117
    "Oye, ¿Yuka? ¡Deja de andarte con rodeos y ve al grano!",  # 118
    "S-Sí... ¿Sabes? Cuando llegue... la hora de... Piedra-Papel-Tijeras, yo usaré piedra...",  # 119
    "¿Eh?",  # 120
    "Ma-Makoto, pensé... que si tú... usaras... piedra... en esa ocasión también... estaría bien...",  # 121
    "... A ver si estoy pensando lo mismo que tú.",  # 122
    "Cuando haya que dividirnos en parejas con Piedra-Papel-Tijeras, seguiremos usando piedra. Así, en caso de que nos dividan en 2-2-1, tú no serás la que queda sola, ¿verdad?",  # 123
    "Tú... puede que tengas razón.",  # 124
    "No es “puede que” tengas razón, es que la tienes, ¿verdad?",  # 125
    "... S... Sí.",  # 126
    "Aunque titubea al decirlo, me hace un gesto de cabeza tranquilo.",  # 127
    "¡Ya ves! ¡De verdad tienes miedo, ¿verdad!?",  # 128
    "¡N-N-N-No tengo miedo en la vida!",  # 129
    "Su tono dice todo lo contrario...",  # 130
    "Ok, entiendo, entiendo. Bueno, lo pensaré.",  # 131
    "“Lo pensaré”... ¡¿lo vas a hacer o no!?",  # 132
    "Quién sabe...",  # 133
    "Bueno, suena divertido, así que igual y lo intento.",  # 134
    "Tras decir esas palabras, vuelvo a pisar el matorral.",  # 135
    "E-Espera〜",  # 136
    "Yuka viene a trote detrás de mí.",  # 137
    "Los demás ya se adelantaron tanto que ya no podemos verlos.",  # 138
    "Entonces, ¡vámonos♪",  # 139
    "Solo Kurumi parece estar entusiasmada mientras guía al grupo hacia el bosque.",  # 140
    "Todos la siguen muy de cerca, como suplicándole que no los deje atrás.",  # 141
    "Justo cuando estaba a punto de pisar el matorral...",  # 142
    "Oye, Makoto-kun...",  # 143
    "... Me doy la vuelta cuando alguien detrás de mí llama mi nombre de repente.",  # 144
    "Izumi-san... ¿pasó algo?",  # 145
    "S-Sí... ¿E-Eh?",  # 146
    "Así que de verdad vamos a hacer esta Prueba de Valor, ¿verdad?",  # 147
    "Sí.",  # 148
    "Y en una Prueba de Valor, la gente suele formar parejas, ¿verdad?",  # 149
    "Bueno, así es como se hace normalmente.",  # 150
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
