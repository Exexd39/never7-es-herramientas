# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D2N_1.txt (134 bloques).
Ninguna linea EN lleva secuencias de control: ninguna ES debe llevarlas.
Guion largo: U+2015 (―); sin guillemets (fuera de la tabla de glifos)."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D2N_1.txt"

ES = [
    "Después de cenar... bajamos todos a Moon Beach y nos sentamos en círculo.",  # 1
    "Sin un motivo especialmente determinado.",                                 # 2
    "Solo que la luna estaba tan azul aquella noche...",                        # 3
    "Oye, Izumi-san, ¿en la punta de aquel cabo hay algo?",                     # 4
    "Yuka señala hacia el sureste mientras hace la pregunta.",                  # 5
    "Siguiendo su dedo con la vista, veo un acantilado que avanza hacia el mar, con un haz de luz blanca girando sobre su punta.",  # 6
    "Ah, ¿ese? Ese es...",                                                      # 7
    "¡Jajaja! Cualquiera ve que es un faro, ¿verdad, Izumi-san?",               # 8
    "No sé si es tan obvio... pero tienes razón. Es un faro.",                  # 9
    "Bajo el faro está el Parque Mirador. ¡Se dice que la vista desde allí es lo máximo!",  # 10
    "Ah, ya... Así que ese era el Parque Mirador...",                           # 11
    "Desde Moon Beach se veía ese parque, qué cosa.",                            # 12
    "De pronto, la imagen de Kurumi de esta mañana, mirando el mar desde la punta del cabo con expresión solitaria, se posa vagamente en mi mente.",  # 13
    "Mmm...",                                                                   # 14
    "“Declara tus sentimientos en el Cabo del Amor y llévalos a cabo en la Ensenada del Amor.”",  # 15
    "¿Eh...? ¿Qué es eso?",                                                     # 16
    "Es una tradición antigua de esta isla.",                                   # 17
    "Si un hombre y una mujer se declaran bajo ese faro, se dice que su amor dará fruto.",  # 18
    "Oh〜",                                                                      # 19
    "Y para consumar su amor, los dos van a la ensenada cercana... Es decir, su amor dará fruto en Princess Beach.",  # 20
    "¿Su amor... dará fruto?",                                                  # 21
    "Sí. El nombre de Princess Beach, “Himegahama”, en realidad proviene de “Himegoto wo suru hama”, la Playa de los Secretos...",  # 22
    "¿Secretos?",                                                               # 23
    "S-Sí... secretos.",                                                        # 24
    "Al decirlo, las mejillas de Izumi-san se tiñeron de un rojo vivo.",        # 25
    "...¡Vaya, Haruka-chan, en eso no se ahonda!",                              # 26
    "...?",                                                                     # 27
    "Haruka inclina la cabeza con gesto interrogante.",                         # 28
    "Pero Izumi-san, según el mapa, me pareció ver otro cabo por aquí cerca.",  # 29
    "¿Eh...? S-Sí... ¿Te refieres a ese cabo que está un poco al oeste del Parque Mirador?",  # 30
    "¡Ese, ese mismo!",                                                         # 31
    "¿Y saben? Pensaba que si existe un “Cabo del Amor”, a lo mejor ese otro cabo también tiene lo suyo.",  # 32
    "¿Mmm? ¿Por qué se te ocurre eso?",                                         # 33
    "¿No lo saben? En el mapa hay un símbolo de torii en la punta de ese cabo.",  # 34
    "En otras palabras, ¡ahí hay un santuario! ¿Verdad, Izumi-san?",            # 35
    "S-Sí...",                                                                  # 36
    "¿Será cosa mía, o Izumi-san suena muy inquieta...?",                       # 37
    "Yo pienso que declararse frente al santuario en vez de bajo el faro da una sensación de mucha mayor protección divina.",  # 38
    "Mmm, ya veo...",                                                           # 39
    "Las miradas de todos se vuelven de golpe hacia Izumi-san.",                # 40
    "―¿Y la verdad cómo es?",                                                    # 41
    "Todos esperamos esa respuesta.",                                           # 42
    "Al rato...",                                                               # 43
    "No.",                                                                      # 44
    "...Izumi-san niega con la cabeza y prosigue.",                              # 45
    "Eso es absolutamente imposible.",                                          # 46
    "Porque, ven...",                                                            # 47
    "La verdad es que es un lugar con un pasado oscuro al que ni los locales se acercan...",  # 48
    "Y entonces Izumi-san, bañada por la pálida luz de la luna, empieza a contar la historia con voz lenta y serena...",  # 49
    "Aquel santuario... su nombre oficial es “Shiki no Mori”, escrito “Shi-Ki-Mori”, pero dicen que antaño los caracteres de “Shi” y “Ki” eran otros.",  # 50
    "Según esta grafía antigua, el santuario se habría construido para adorar al “Demonio de la Muerte”... o eso parece.",  # 51
    "Mientras Izumi-san sigue explicando, escribe con el dedo en la arena las dos formas de “Shiki no Mori” (司紀杜 / 死鬼杜).",  # 52
    "“Muerte” (死) para “Shi” y “demonio” (鬼) para “Ki”, es decir, “un demonio que gobierna la muerte”. Un dios malvado y violento que maldice y da muerte a las personas.",  # 53
    "Según esta historia...",                                                    # 54
    "En aquellos tiempos, la gente creía que las epidemias y los desastres eran obra de la ira del dios demonio, y ofrecían hasta sacrificios vivos para calmarlo...",  # 55
    "...O eso dice la leyenda.",                                                # 56
    "Mmm...",                                                                   # 57
    "Pero vamos, una leyenda es una leyenda... como el Jinete Sin Cabeza sigue siendo el Jinete Sin Cabeza... ¿verdad?",  # 58
    "Por supuesto, yo también lo deseché como un simple mito o folclore... Al menos al principio...",  # 59
    "Pero entonces...",                                                         # 60
    "Qué〜, así que estaban acá〜",                                              # 61
    "Nos giramos y vemos a una chica corriendo hacia nosotros, levantando nubes blancas de arena.",  # 62
    "Kurumi...",                                                                # 63
    "Jadeo, jadeo... Saki-san dijo “ya puedes irte a casa”, así que Kurumi volvió... ¡Uf!",  # 64
    "Suelta un gran suspiro y recupera el aliento.",                            # 65
    "Oye, ¿de qué estaban hablando? ¿Por qué están todos sentados en círculo así...?",  # 66
    "¿Por casualidad están haciendo un ritual para invocar OVNIs?",              # 67
    "¡Uhm, casi! No son OVNIs, ¡es un relato de fantasmas!",                    # 68
    "¡No es de fantasmas, es de onis! ¿Me estás escuchando, Yuka?",             # 69
    "Te escucho... Fantasmas y onis, ¿qué tanta diferencia hay?",               # 70
    "Para mí son cosas muy distintas...",                                        # 71
    "¿Y? ¿Qué pasa con esos onis?",                                             # 72
    "¡Esos onis viven en un templo cercano!",                                   # 73
    "¡No es un templo, es un santuario! Y nadie dijo que vivan ahí.",           # 74
    "Qué interesante... ¿un santuario...?",                                     # 75
    "Izumi-san nos estaba contando justo ahora una leyenda sobre ese santuario.",  # 76
    "Mmm...",                                                                   # 77
    "Kurumi, ¿nunca habías oído hablar de ese santuario?",                      # 78
    "No. ¡Es la primera vez que Kurumi lo oye!",                                 # 79
    "Entonces, ¡qué bien, justo a tiempo!",                                     # 80
    "Parece que a Kurumi le encantan estas historias: se le iluminan los ojos mientras se sienta en la arena.",  # 81
    "Venga, Izumi-san, ¿sigues?",                                               # 82
    "S-Sí...",                                                                  # 83
    "........",                                                                  # 84
    "Sin embargo, por algún motivo, Izumi-san no habla.",                        # 85
    "Con la cabeza aguachada en silencio, clava la vista en un punto de la playa.",  # 86
    "Izumi... san?",                                                            # 87
    "Al oír la voz apaciguadora de Yuka, Izumi-san parece volver en sí y levanta despacio la cabeza.",  # 88
    "A ver...",                                                                 # 89
    "¿Por dónde iba?",                                                          # 90
    "Ibas por “yo también al principio pensaba que era una simple leyenda”.",   # 91
    "Ya veo... Sí, es verdad. Al escuchar la historia por primera vez, yo también dudé. Pero luego...",  # 92
    "Pero luego fui oyendo a pescadores locales, a la anciana agricultora y a otras personas.",  # 93
    "Cuando supe que en realidad se habían producido varios incidentes en ese santuario, ya no pude verlo como una simple leyenda...",  # 94
    "¿Saben ustedes qué significa ser “raptado de la nada”?",                    # 95
    "¿Raptado de la nada?",                                                     # 96
    "Cuando alguien desaparece sin más preámbulo.",                             # 97
    "Exacto. Hoy en día se le llama “desaparición” o “fuga”...",                  # 98
    "La verdad es que algo así, un rapto de la nada, ocurre en ese santuario.",  # 99
    "En resumen: muchas personas... no, decenas de personas fueron a ese santuario con el tiempo, y nunca regresaron.",  # 100
    "¡Eso es imposible!",                                                       # 101
    "No. Ocurrió de verdad.",                                                   # 102
    "No solo salió en el periódico local, sino también en las noticias nacionales. Aun así, con el tiempo ha habido incontables desapariciones... una y otra vez...",  # 103
    "Incluso confirmé esta información en los registros de la alcaldía de la isla.",  # 104
    "........",                                                                  # 105
    "La gente de esta isla dice que esa serie de desapariciones fue “una maldición del Demonio de la Muerte” o que “fueron arrastrados al infierno por el Demonio de la Muerte”.",  # 106
    "Por supuesto, yo no llego a creer del todo eso del Demonio de la Muerte...",  # 107
    "Aun así, desde entonces nadie se acerca ya a aquel santuario... al “Shiki no Mori Shrine”.",  # 108
    "Mmm...",                                                                   # 109
    "El frío viento de la noche arrastra la arena de la playa.",                 # 110
    "Cada pocos segundos, la luz giratoria del faro cruza la oscuridad azul intensa.",  # 111
    "El sonido incesante de las olas seguía resonando solemne.",                 # 112
    "Oye, chicos...",                                                           # 113
    "¿Y si nos vamos de gira misteriosa?",                                      # 114
    "La pregunta repentina de Kurumi rompe el silencio.",                       # 115
    "¿“Gira misteriosa”?",                                                      # 116
    "Sí. Kurumi quiere ir a ver ese tal “Shiki no Mori Shrine” y comprobar si los rumores son ciertos.",  # 117
    "¿Qué les parece? Suena divertido, ¿no?",                                  # 118
    "Entonces...",                                                              # 119
    "¡No, no, no! ¡De ninguna manera!",                                         # 120
    "...Izumi-san amonesta a Kurumi con una expresión más seria que nunca.",    # 121
    "¿Eh? ¿Por qué no?",                                                        # 122
    "¡¿Por qué no!?",                                                           # 123
    "¿Me estás escuchando, Kurumi? Lo que acabo de contar no es broma, ¿eh? ¿Entendido?",  # 124
    "Kurumi entiende... Pero... si solo miramos de lejos, entonces...",          # 125
    "Ves, no entiendes. ¡No entiendes nada!",                                   # 126
    "Pero...",                                                                  # 127
    "¡No hay pero! ¡Si es no, es no!",                                          # 128
    "¿De acuerdo? ¿Entendido?",                                                # 129
    "Buuh...",                                                                  # 130
    "Para ser sincero, las palabras de Izumi-san no tenían piezas ni cabeza.",   # 131
    "Aun así, desde fuera, sus palabras tenían una fuerza coercitiva tan aterradora que hasta a mí me estremecía.",  # 132
    "¿Es realmente tan peligroso el Shiki no Mori Shrine?",                     # 133
    "...No logro entenderlo del todo...",                                        # 134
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
