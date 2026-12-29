# -*- coding: utf-8 -*-
"""Plantilla de aplicacion POR LOTE: reemplaza los placeholders de los bloques
globales [START, START+len(ES)-1] del capitulo indicado. No toca el resto."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D3N_2.txt"
START = 601   # numero de bloque global del primer item de ES

ES = [
    "Bueno, entonces, ¡Grupo número uno, nos vamos!♪",  # 1
    "Kurumi, con gran ánimo, me toma de la mano y corre hacia adelante.",  # 2
    "Buen trabajo.",  # 3
    "Gracias... bueno, ¿qué hacemos ahora?",  # 4
    "¿Sobre qué?",  # 5
    "Sobre el plan.",  # 6
    "La verdad es...",  # 7
    "Kurumi saca varias cosas de una bolsa que había traído a escondidas.",  # 8
    "¡¡Tará!!",  # 9
    "Saca una linterna, cuerda, una máscara aterradora y... konnyaku...?",  # 10
    "¿Konnyaku?",  # 11
    "¿Desde cuándo que tienes todas estas cosas listas?",  # 12
    "Jeje, ¿qué crees? ¡Es la Magia KuruKuru de Kurumi♪",  # 13
    "........",  # 14
    "Entonces, ¿cuál es el plan?",  # 15
    "Primero, ¡Kurumi se pondrá la máscara y se esconderá dentro del pozo!♪",  # 16
    "Ya veo, ¿y luego?",  # 17
    "Luego, si alguien viene, le alumbraremos desde abajo... Ooooooo, boooooo, woooooo...",  # 18
    "Oh ho, ¿y luego?",  # 19
    "En ese instante, ¡Onii-chan-",  # 20
    "¿Yo?",  # 21
    "¡Lo asustarás por detrás!",  # 22
    "¿Cómo así?",  # 23
    "¡Usando el konnyaku y goteándoselo en el cuello!",  # 24
    "¿A gotitas?",  # 25
    "Se llama... ¡La Máscara Aterradora y el Konnyaku Frío que Gotea, Tan Efectivo como una Estrategia de Dieta!♪",  # 26
    "Maldita sea, ¡qué nombre tan largo!",  # 27
    "........",  # 28
    "Pero, ¿cómo me las arreglo para acercarme a sus espaldas?",  # 29
    "¡Si me giro con el konnyaku en la mano, solo pareceré un idiota!",  # 30
    "Jeje, ¡para eso está la cuerda!",  # 31
    "Oh ho.",  # 32
    "¡Onii-chan, busca una rama por aquí y amarra la cuerda para colgar el konnyaku!",  # 33
    "Y luego, escóndete en un arbusto cercano y desde ahí hazlo... Después, esa persona...",  # 34
    "Se estremecerá de terror, gritará de agonía y se ensuciará horriblemente...",  # 35
    "........",  # 36
    "Kurumi lo llamará...",  # 37
    "¡¡Ya basta!!",  # 38
    "¡Ay, ya! ¡Kurumi pasó meses perfeccionando este plan!",  # 39
    "¡Mentiroso!",  # 40
    "Pero es un buen plan, ¿verdad?",  # 41
    "........",  # 42
    "¿Cómo debería responder?",  # 43
    "Está bastante bien.",  # 44
    "No es más que un juego de niños.",  # 45
    "Bueno, está bastante bien.",  # 46
    "Si fuera Yuka, se orinaría del miedo.",  # 47
    "¡Eso, eso!",  # 48
    "¡Acabas de ganar un montón de puntos a mis ojos!",  # 49
    "¿En serio?♪",  # 50
    "Sí, en serio.",  # 51
    "¿En serio, en serio?♪",  # 52
    "En serio.",  # 53
    "¡Entonces, ¿qué tal una recompensa!?",  # 54
    "¿Eh?",  # 55
    "Un re-ga-lo♪",  # 56
    "Eh... ¿qué tipo de recompensa?",  # 57
    "¡Piénsala tú mismo!",  # 58
    "........",  # 59
    "Entendido, entendido. Qué buena niña...",  # 60
    "Le acaricio la cabeza a Kurumi, como si fuera una perrita.",  # 61
    "Ay, ya, no trates a Kurumi como una niña...",  # 62
    "¿Este tipo de cosas no te hace feliz?",  # 63
    "¡¡No me hace feliz!!",  # 64
    "Entonces, ¿qué te haría feliz?",  # 65
    "Bueno, emm-",  # 66
    "No es más que un juego de niños.",  # 67
    "¡Oye! Entonces, ¿se te ocurre alguna idea mejor?",  # 68
    "¿Eh? Hmm...",  # 69
    "........",  # 70
    "No te burles del plan de Kurumi si tú mismo no se te ocurre nada.",  # 71
    "Oye, yo todavía soy capaz de inventar algo.",  # 72
    "Entonces, piensa algo mejor.",  # 73
    "S-Sí.",  # 74
    "........",  # 75
    "Bueno, si usamos este konnyaku...",  # 76
    "¿Si usamos el konnyaku?",  # 77
    "(Maldita sea, tengo que pensar en algo...)",  # 78
    "Emmm-",  # 79
    "¿Qué vas a-",  # 80
    "¡¡Ah, la encontré!!",  # 81
    "¡¡AHHHHHHHH!!",  # 82
    "Hacía mucho ruido por aquí, así que la encontré enseguida.",  # 83
    "¡¡Maldita sea!!",  # 84
    "¡¡Geeeeeeez, Onii-chan... TU IDIOOOOOOOOTA!!",  # 85
    "........",  # 86
    "El adoquín está agradablemente fresco. Una brisa agita los árboles cercanos y me deja de algún modo inquieto.",  # 87
    "Kurumi dijo que casi todos los enterrados en este grupo de tumbas cubiertas de musgo son muenbotoke. No creo en absoluto en fantasmas ni monstruos, pero estar aquí me hace sentir extrañamente inseguro.",  # 88
    "Haruka, que camina a mi lado con su acostumbrada cara de piedra, no se muestra para nada afectada por esta atmósfera. ¿Es que no tiene imaginación?",  # 89
    "Kurumi conoce bien este lugar. Ahora que lo pienso, antes dijo que todos los que duermen aquí son muenbotoke...",  # 90
    "El silencio me está matando. Vaya, no deberíamos haber hecho este Test de Valentía.",  # 91
    "¿“Muenbotoke”?",  # 92
    "¿No lo sabes? Cuando alguien muere y no tiene familia ni parientes que lo entierren, se convierte en muenbotoke.%K%PMira, la palabra se escribe con los caracteres “nada” (無), “vínculo” (縁) y “difunto” (仏)... una persona muerta sin ningún vínculo con nadie.",  # 93
    "No hay “vínculos”...",  # 94
    "Suena muy solitario, morir sin tener a nadie que se preocupe por ti.",  # 95
    "Cuando yo muera, probablemente a nadie le importará tampoco...",  # 96
    "Haruka... ¿qué estás diciendo?",  # 97
    "Es porque solo soy el reemplazo de alguien... porque no soy más que una copia...",  # 98
    "Haruka... no voy a perdonarla por hablarte así.",  # 99
    "¿...?",  # 100
    "Me refiero a Saki. ¿Qué le da derecho a mirarte con desprecio así? Eso no está bien.",  # 101
    "¿De verdad piensas eso?",  # 102
    "Sí. Me enoja pensar en lo del océano ayer, y también en lo de hoy... Pero, ¿cómo supo desde el principio que eres un clon?",  # 103
    "........",  # 104
    "¿Pasó algo entre tú y Saki? ¿Anteayer no fue la primera vez que se conocían?",  # 105
    "........",  # 106
    "Haruka comienza a alejarse de mí. Se dirige hacia el adoquín junto a una gran tumba llamativa.",  # 107
    "La cara de Haruka dice: “No quiero hablar de Saki.” Ignorando eso, me acerco a ella. Me sorprende en parte poder leer las emociones en la cara de Haruka...",  # 108
    "¿No fue la primera vez, verdad?",  # 109
    "Una ráfaga repentina de viento pasa junto a mí, haciendo que los árboles suenen como en un alboroto.",  # 110
    "¡CRASH! Resbalo en el adoquín. Recupero el aliento y miro a Haruka.",  # 111
    "Los ojos de Haruka brillan de curiosidad. Se agacha y empieza a arrastrarse.",  # 112
    "Para... deja de portarte tan raro. Vamos, levántate...",  # 113
    "Haruka no hace caso a mis palabras, y oigo el sonido de raspado contra el adoquín.%K%PEstá completamente oscuro; no veo nada. Esto es lo que llaman la oscuridad verdadera.",  # 114
    "Me levanto de un salto de inmediato. Intentaría huir, pero Haruka me agarra un tobillo antes de que pueda hacerlo.",  # 115
    "Ella me robó.",  # 116
    "¿Te robó?",  # 117
    "Haruka sigue aferrada a mi pierna mientras dice esto.",  # 118
    "No fue solo ese día... volvió a robármelo...",  # 119
    "¿Qué? ¿Qué te robó?",  # 120
    "Mi...",  # 121
    "―Entonces, en ese momento.",  # 122
    "¡¡¡KYAAAAAAAAAAAAAAAAAAAAA!!!",  # 123
    "Haruka y yo nos damos la vuelta al oír ese grito espeluznante proveniente de atrás.",  # 124
    "¡¡¡WAAAAAAAAAAAHHHHHH!!!",  # 125
    "Mientras el llanto se hace más fuerte, vemos una sombra negra corriendo hacia nosotros a gran velocidad...",  # 126
    "... Es Yuka.",  # 127
    "¿Q-Qué te pasa, Yuka!?",  # 128
    "C-C-C-C-C-C...",  # 129
    "¡Cálmate!",  # 130
    "Le agarro firme los hombros a Yuka y la calmo.",  # 131
    "Ca-Ca-Cabeza-Cabeza...",  # 132
    "¿Cabeza??",  # 133
    "Al poco rato...",  # 134
    "Jaah, jaah... Ya, no te vayas a correr sin decir nada, ¡Yuka-chan!",  # 135
    "... Izumi, que estaba emparejada con Yuka, llega hasta nosotros, muy sin aliento.",  # 136
    "¡Eso era un perro! ... ¡Solo era un cachorro asomando la cabeza de los arbustos!",  # 137
    "Un cachorro...? Quién diría que habría un cachorro en este cementerio...",  # 138
    "... Espera un momento, ¿eso fue lo que asustó a Yuka...!?",  # 139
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
