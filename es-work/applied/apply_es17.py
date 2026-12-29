# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D2A_1.txt (146 bloques).
Solo el bloque 1 replica codigos EN: ...%N...%N..."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D2A_1.txt"

ES = [
    "...%N...%N...",                                                             # 1
    "Hoy hacía un calor agradable.",                                             # 2
    "Ni una sola nube en el claro cielo primaveral. Del mar sopla un viento que trae el dulce aroma de las flores.",  # 3
    "Dos pájaros blancos cruzan la superficie del mar jugueteando.",            # 4
    "Una gaviota... ¿o será una gaviota patinegra?",                            # 5
    "En fin, solo había una cosa que me preocupaba.",                            # 6
    "A diferencia de ayer, las olas están enormes.",                             # 7
    "A pesar de lo bueno del clima y de que el viento no es fuerte, el rugir de las olas al romperse retumba en todo alrededor.",  # 8
    "Las olas...",                                                              # 9
    "Haruka murmura esas dos solas palabras.",                                   # 10
    "Aun así, esas palabras nos bastan para entender lo que quiere decir.",     # 11
    "El grueso y liso rizo de las olas sube y baja, como si fuera la lengua de un monstruo marino.",  # 12
    "En la puerta de Lunabeach había un cartel de “PREPARANDO”.",                # 13
    "Como Izumi-san dijo ayer que “la tienda mañana cierra”, era de esperarse.",  # 14
    "Todo estaba planeado.",                                                     # 15
    "Fue por la cita de anoche: invitar a Kurumi e Izumi-san a la piscina.",     # 16
    "Yuka se para frente a la puerta y tira del picaporte para abrirla.",       # 17
    "Por supuesto, está cerrada con llave.",                                     # 18
    "¿Qué hacemos?",                                                            # 19
    "Yuka se vuelve hacia mí en busca de consejo.",                              # 20
    "Probablemente deberíamos probar por la puerta trasera-",                   # 21
    "Justo cuando estoy respondiendo...",                                        # 22
    "¡Perdón! ¡Debí haber dejado la puerta destripada!",                        # 23
    "Izumi-san aparece disculpándose en tono alegre.",                           # 24
    "Ah, buenos días.",                                                          # 25
    "¡Buenos días♪",                                                             # 26
    "Bueno, ¿ya están todos listos, Izumi-san?",                                # 27
    "Mmm... sobre eso...",                                                      # 28
    "Izumi-san frunce las cejas con cara de vergüenza.",                         # 29
    "La verdad es que quizá tenga que pasároslo...",                            # 30
    "??",                                                                       # 31
    "Bueno, ¿y si seguimos esta conversación dentro?",                           # 32
    "Venga, ¡entren, entren!",                                                   # 33
    "¿Ya desayunaron?",                                                         # 34
    "No, todavía no lo hicimos...",                                              # 35
    "Entonces, ¿qué tal si les preparo algo rápido?",                           # 36
    "No hace falta, ya nos invitaste a cenar ayer...",                          # 37
    "Además, ¿la piscina no tendrá alguna cafetería, no?",                      # 38
    "Al oír eso, Okuhiko se muestra decepcionado.",                              # 39
    "Bueno, no es que no lo entienda.",                                         # 40
    "Yo también quería probar el desayuno que hace Izumi-san.",                 # 41
    "Lo importante es lo de antes...",                                          # 42
    "Pareces bastante preocupada por algo...",                                  # 43
    "S-Sí... E-Eso... es que...",                                               # 44
    "Izumi-san balbucea esto.",                                                 # 45
    "Entonces, allá...",                                                        # 46
    "Buenos... días...",                                                        # 47
    "Kurumi sale a la terraza, como si le costara mucho arrancar esas palabras.",  # 48
    "Tiene la cara de un atardecer lluvioso.",                                  # 49
    "¿Qué pasa, Kurumi-chan?",                                                  # 50
    "Sí... A Kurumi... le duele un poco la cabeza...",                          # 51
    "¿Estás bien?",                                                             # 52
    "Mmm...",                                                                    # 53
    "Probablemente no.",                                                        # 54
    "Con eso, mejor no vayas a la piscina.",                                     # 55
    "Sí... Lo siento...",                                                       # 56
    "No hace falta que te disculpes...",                                        # 57
    "En fin, hoy descansa un rato, ¿de acuerdo?",                               # 58
    "Saki le dice esto con amabilidad.",                                         # 59
    "Kurumi asiente quedamente mientras mira la mesa.",                         # 60
    "Así que andamos...",                                                       # 61
    "¿Eh?",                                                                     # 62
    "Lamento decepcionarlos, pero ¿podrían ir ustedes cinco solos?",            # 63
    "“¿Ir los cinco solos?”... Entonces tú no vienes con nosotros, Izumi-san?",  # 64
    "Sí. Tengo que quedarme con esta.",                                         # 65
    "Izumi-san lo dice mientras acaricia la cabeza de Kurumi.",                 # 66
    "¡Está bien! ¡Kurumi está bien sola!",                                      # 67
    "Vete con ellos, Onee-chan.",                                               # 68
    "Pero...",                                                                  # 69
    "Izumi-san pone cara de problema.",                                         # 70
    "Dudo si decir algo, pero siento que no es asunto mío mezclarme, así que me callo.",  # 71
    "Las hermanas se quedan en silencio, mirándose a los ojos un buen rato.",   # 72
    "¿De verdad estás bien?",                                                   # 73
    "¡¡Kurumi está bien!!",                                                     # 74
    "Kurumi lo dice con firmeza, como si hubiera olvidado que le duele.",       # 75
    "Bueno, si así lo dice... En cuanto a Izumi-san...",                        # 76
    "De acuerdo. Entonces, ¿qué tal si me apunto yo también?",                 # 77
    "...Su rostro se ilumina con una sonrisa amable.",                          # 78
    "¡Pero tienes que descansar, ¿eh!?",                                        # 79
    "Por supuesto, no olvida darle un último aviso a Kurumi antes de irse.",     # 80
    "Lo más rápido para llegar al Tsukiya Hotel es cruzando Moon Beach.",       # 81
    "Como nómadas del desierto, caminamos en columna a lo largo de la orilla.",  # 82
    "Okuhiko va a la cabeza, saltando de alegría como un niño no sé por qué.",   # 83
    "Detrás de él va la siempre alegre Yuka, tan entusiasmada como Okuhiko.",    # 84
    "A su vez, detrás van Saki e Izumi-san, conversando alegremente de algo.",   # 85
    "Las chicas van un poco más adelante que yo...",                             # 86
    "Al final de la columna va Haruka, arrastrando los pies pesadamente.",      # 87
    "(Haruka... ¿qué pasa?)",                                                   # 88
    "Pienso esto mientras le echo un vistazo por encima del hombro.",           # 89
    "Aunque Haruka no es precisamente el tipo alegre, ahora mismo tiene una cara de estar hundida como nunca.",  # 90
    "(¿Será que en realidad no quería ir a la piscina?)",                        # 91
    "Sin aparentar nada, reduzco el paso y espero a que Haruka me alcance.",     # 92
    "Y entonces...",                                                           # 93
    "...Ocurre algo un poco inesperado.",                                       # 94
    "Cuando Haruka pasa a mi lado, me agarra de la muñeca.",                    # 95
    "No, eso podría malinterpretarse...",                                       # 96
    "Para ser exactos, me agarró de la muñeca.",                                # 97
    "Sorprendido, me giro hacia Haruka.",                                        # 98
    "¿Qué...",                                                                  # 99
    "Intento preguntar “¿qué pasa?”, pero por alguna razón no puedo continuar.",  # 100
    "¿Será por sus marcados ojos solitarios?",                                  # 101
    "Brillaban como una estrella que se desvanece en la luz del amanecer.",      # 102
    "...Kurumi.",                                                               # 103
    "Lo dice quedamente.",                                                      # 104
    "¿Eh?",                                                                     # 105
    "Aunque la oí bien, le pido que repita por instinto.",                      # 106
    "Me pregunto... ¿Kurumi estará bien...?",                                   # 107
    "Murmura esto con tristeza mientras aprieta más mi muñeca.",                # 108
    "¿Está tan preocupada por Kurumi...?",                                      # 109
    "¿Porque dijo que le dolía la cabeza...?",                                  # 110
    "Calmar a Haruka",                                                          # 111
    "La verdad es que yo también me preocupo por Kurumi.",                      # 112
    "¡No te preocupes, estará bien!",                                           # 113
    "Lo digo con el tono más alegre que puedo.",                                # 114
    "Después de todo, cuando discutía con Izumi-san parecía bastante animada, ¿no?",  # 115
    "¿Crees...?",                                                               # 116
    "Claro.",                                                                   # 117
    "Un dolor de cabeza no es nada tan serio como para preocuparse...",         # 118
    "Además, tú también has tenido dolores de cabeza, ¿verdad?",                # 119
    "...",                                                                      # 120
    "Por ejemplo, por “verse obligado a pasar una semana entera con un montón de extraños sinvergüenzas”, quizá?",  # 121
    "Al oír eso, la comisura de los labios de Haruka se relaja un poco.",       # 122
    "Y uno de esos tipos, con ese pelo tipo mullet, parecía un punk rockero de pacotilla...",  # 123
    "Sigo añadiendo mi broma y por fin Haruka echa una risita.",                # 124
    "Verla reír me anima y procuro rematar con un chiste aún mejor...",         # 125
    "No, más que punk rockero de pacotilla, era más bien-",                     # 126
    "Un trapeador.",                                                           # 127
    "De pronto Haruka interviene.",                                             # 128
    "¿Eh? ¿Como el trapeador con el que se limpia el suelo?",                   # 129
    "Eso es.",                                                                  # 130
    "¿Que el pelo de Okuhiko se parece a un trapeador?",                       # 131
    "Mmm, ya veo... Puede que sea la mejor manera de describirlo.",              # 132
    "Ya veo. Entonces, ¡para resumir, no tienes que preocuparte!",              # 133
    "¿No sería horrible que Kurumi viera ese trapeador empapado, reluciente y sucio y se enfermara?",  # 134
    "Solo de pensarlo me duele la cabeza... Imagínate verlo en persona.",        # 135
    "Haruka, que hasta ahora había sido tan reservada, sonríe con total naturalidad.",  # 136
    "¡Así que no hay nada de que preocuparse!",                                 # 137
    "A pesar de que esto es un absoluto disparate...",                           # 138
    "Sí, entendido.",                                                           # 139
    "...Haruka murmura esto y suelta quedamente mi muñeca.",                    # 140
    "Y así, seguimos camino de la piscina.",                                    # 141
    "Ahora Haruka va varios pasos por detrás de mí.",                           # 142
    "(Aun así...)",                                                              # 143
    "Camino, reflexionando sobre lo que acaba de pasar.",                       # 144
    "(Aun así, preocuparse tanto por algo tan trivial como un dolor de cabeza...)",  # 145
    "(Haruka puede parecer fría a primera vista, pero quizá por dentro sea una chica amable y cariñosa...)",  # 146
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
