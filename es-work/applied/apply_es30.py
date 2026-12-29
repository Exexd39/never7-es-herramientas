# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D3A_2.txt (122 bloques).
Ninguna linea EN lleva secuencias de control: ninguna ES debe llevarlas."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D3A_2.txt"

ES = [
    "Haruka y yo empezamos a caminar, recibiendo la brisa suave.",             # 1
    "Me esforzaba por tratar temas lo más animados posible.",                   # 2
    "Casi no respondía. Más que sin interés, pensé que simplemente no entendía de qué hablaba.",  # 3
    "De pronto, Haruka me agarró del brazo.",                                   # 4
    "Al girar la cabeza, la veo clavándome una mirada seria.",                  # 5
    "Su rostro, normalmente inexpresivo, se endurece cada vez más, y todo el cuerpo parece tensarse.",  # 6
    "Cumplí la promesa, ¿verdad?",                                              # 7
    "“Sí, la cumpliste.”",                                                       # 8
    "“...B-Bueno, sí.”",                                                         # 9
    "Sí, la cumpliste.",                                                        # 10
    "Le devuelvo a Haruka la sonrisa más amable de la que soy capaz.",         # 11
    "Sí.",                                                                      # 12
    "Haruka asiente.",                                                          # 13
    "La dureza de su expresión se afloja un poco.",                             # 14
    "Parece un poco contenta.",                                                 # 15
    "Satisfecha con mi respuesta, al parecer, Haruka relaja la tensión del cuerpo.",  # 16
    "Entonces, como recordando de golpe que me tenía del brazo, lo suelta y baja la cabeza.",  # 17
    "...B-Bueno, sí.",                                                          # 18
    "¿Eh? ¿Fue raro? ¿Hice algo raro?",                                         # 19
    "No es eso, pero...",                                                       # 20
    "¿“Pero”... qué?",                                                          # 21
    "Nada... En fin, sí, cumpliste la promesa.",                                # 22
    "Le sonrío y ella relaja los hombros. Al darse cuenta de que me tenía del brazo, lo suelta y baja la cabeza.",  # 23
    "Ya veo...",                                                                # 24
    "Haruka es como una niña. Camina con pasos tambaleantes de quien no sabe nada. Pensándolo, se ve bastante tierna.",  # 25
    "En ese momento, nuestra mirada se cruzó.",                                 # 26
    "La belleza de aquella expresión dura me sobresaltó.",                      # 27
    "Me sentía yo mismo algo descompasado, una sensación extraña.",              # 28
    "Al llegar al espigón, me puse a preparar el equipo de pesca.",             # 29
    "Haruka come distraídamente el pan que compró de camino.",                  # 30
    "Parece aburrirse.",                                                        # 31
    "Pero para Haruka lo único importante era cumplir la promesa, así que la pesca ya le daba igual.",  # 32
    "Cuando termino de preparar el equipo, le doy una de las cañas a Haruka y la hago lanzar el sedal al mar.",  # 33
    "Yo también lanzo el mío, que reposa junto al suyo.",                       # 34
    "¿Y ahora qué hago?",                                                       # 35
    "Esperar a que el señor enemigo muerda el anzuelo.",                        # 36
    "¿El señor enemigo?",                                                       # 37
    "Quise decir el pez.",                                                      # 38
    "Ya veo... entonces espero...",                                             # 39
    "Cuando la boya se hunde, empieza el combate.",                             # 40
    "¿Combate?",                                                                # 41
    "Exacto. Por eso al pez le llamo “señor enemigo”.",                          # 42
    "Yo... no entiendo...",                                                     # 43
    "¿Eh?",                                                                     # 44
    "¿Será porque no tengo corazón... que no entiendo...?",                     # 45
    "Eso no tiene nada que ver. Cumpliste tu promesa conmigo, ¿no? Entonces está claro que tienes co... ¡A-Ah, Haruka!",  # 46
    "¡La boya de Haruka se hunde en el mar!",                                   # 47
    "El sedal tira con fuerza brutal y Haruka, por instinto, tira de la caña con todas sus fuerzas. El señor enemigo era de peso ligero, así que se la sacó fácil.",  # 48
    "Le saco el pez del anzuelo, todavía agitado, y se lo enseño a Haruka.",     # 49
    "Lo acoge como en un abrazo y de pronto lo devuelve al mar.",                # 50
    "¿Eh? Oye, ¿qué fue eso?",                                                  # 51
    "Es... porque no tengo corazón...",                                          # 52
    "¿Qué dices? ¿Lo dejaste ir porque querías salvarlo?",                      # 53
    "No... Como no tengo corazón, lo dejo escapar.",                            # 54
    "Eso que dices...",                                                         # 55
    "Los humanos se disputan porque tienen corazón, ¿verdad?",                  # 56
    "¿Eh?",                                                                     # 57
    "Se matan entre sí porque tienen corazón, ¿verdad?",                         # 58
    "........",                                                                   # 59
    "El mundo entero está lleno de masacres... porque la gente tiene corazón, ¿verdad?",  # 60
    "........",                                                                   # 61
    "No se me ocurría nada que responder.",                                      # 62
    "“Eso no es así, Haruka.”",                                                  # 63
    "No se me ocurría nada que responder.",                                      # 64
    "Porque de verdad me pareció que daba en el clavo. Haruka dejó la caña y contempló la distancia. Volvía a su estado frío e inexpresivo...",  # 65
    "“Tengo que hacer algo”, “tengo que decir algo”. Esos pensamientos me cruzaban la cabeza.",  # 66
    "―Pero nada sale de mi boca. Para disimular mi silencio, tomo la caña de Haruka.",  # 67
    "Le pongo el cebo, lo lanzo al mar y se lo paso a Haruka, que me mira fijamente sin apartar los ojos.",  # 68
    "Eso no es así, Haruka.",                                                   # 69
    "Replico, aunque no tenía ninguna respuesta clara.",                        # 70
    "Si me preguntara “¿y por qué?”, no sabría qué responder.",                 # 71
    "Las palabras de Haruka daban en el clavo.",                                # 72
    "Aun así, no quería que ella se lo creyera.",                               # 73
    "No quería que Haruka interpretara que lo sucio es lo único que hay en los humanos.",  # 74
    "Como el deseo de un padre de que su hijo crezca siendo honrado.",          # 75
    "Cierto, el pensamiento de Haruka no es erróneo.",                           # 76
    "Pero eso es solo una de las caras de las personas.",                       # 77
    "¿Por qué...?",                                                             # 78
    "Llegó por fin la pregunta que temía. Busqué una respuesta convincente para Haruka.",  # 79
    "―Pero no sale nada.",                                                       # 80
    "Haruka me mira fijamente, esperando mis palabras.",                        # 81
    "D-Desde el principio, la gente no piensa en matarse... sino en quererse.",  # 82
    "¿Qué diablos estoy diciendo?",                                             # 83
    "Seguro que en los tiempos antiguos la gente pensaba en quererse y vivir en paz.",  # 84
    "Quererse...",                                                              # 85
    "Exacto. Un mundo lleno de paz...",                                         # 86
    "Bah... con qué tono tan solemne me he puesto...",                          # 87
    "Por qué, cuando estoy con Haruka, acabo poniéndome como un profesor que adora dar sermones.",  # 88
    "¿Hace cuánto crees que fue aquello?",                                      # 89
    "Eso es... eh...",                                                          # 90
    "¿Alguna vez leíste “El cuento del cortador de bambú”?",                     # 91
    "B-Bueno... un poco...",                                                    # 92
    "Mentira.",                                                                 # 93
    "No lo había leído, pero es la historia de la princesa Kaguya, ¿verdad?",   # 94
    "De momento, finjo que me sé la historia.",                                 # 95
    "La princesa Kaguya hizo competir a sus pretendientes imponiéndoles tareas imposibles, ¿verdad?",  # 96
    "Sí, eso es. ¿Qué era? Traer tesoros de los confines de la tierra o de las cimas de las montañas.",  # 97
    "A uno le tocó una tela que no se quema al quemarla, y a otro el ojo de un dragón. ...¿Y eso qué?",  # 98
    "Eso da igual...",                                                           # 99
    "Ah, ya...",                                                                # 100
    "Me hundo. Aun así, me esforcé por recordarlo todo...",                      # 101
    "Solo digo que la gente desde antiguo se ha enfrentado así...",              # 102
    "........",                                                                   # 103
    "El pasado del que hablabas es de hace muchísimo tiempo. Un pasado tan lejano como un sueño... muy lejano...",  # 104
    "N-No, eso es... Ven, la competencia de los pretendientes era resultado de su amor por la princesa Kaguya...",  # 105
    "Cierto, puede que hasta la princesa Kaguya amara a sus pretendientes, y por eso les hacía cosas así para poner a prueba su amor...",  # 106
    "........",                                                                   # 107
    "Y así es. Porque se amaban, los pretendientes y la princesa Kaguya se disputaban y se ponían a prueba. Probablemente para tratar de averiguar sus sentimientos mutuos.",  # 108
    "¿Tratar de averiguar...?",                                                 # 109
    "Haruka se queda reflexionando.",                                           # 110
    "Sea en buen o en mal sentido, creo que Haruka no entiende esa forma de pensar.",  # 111
    "Me sentía a la vez contento y solo, como un padre cuya hija crece y deja el nido.",  # 112
    "En ese instante.",                                                         # 113
    "Otra vez, el sedal de Haruka sale disparado mar adentro.",                 # 114
    "¡Mira, Haruka! ¡Otra vez pica! ¡No lo sueltes!",                           # 115
    "Haruka aprieta de golpe la caña.",                                         # 116
    "Al tirar Haruka de la caña, el pez en el agua huye de un lado a otro.",    # 117
    "Me coloco detrás de Haruka y tiramos juntos de la caña. Nuestras manos se superponen. Fue todo tan natural... Haruka estaba absorta en tirar de la caña.",  # 118
    "Como un padre...",                                                         # 119
    "Probablemente sea eso lo que siento. El deseo de que el niño crezca deprisa, pero a la vez de que permanezca siempre ajeno al amor entre un hombre y una mujer.",  # 120
    "Como la Haruka de ahora...",                                               # 121
    "La expresión seria de Haruka, que para mí relumbraba, era algo que quería proteger.",  # 122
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
