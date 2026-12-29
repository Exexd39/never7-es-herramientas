# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D1E_1.txt (90 bloques)."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D1E_1.txt"

ES = [
    "En cuanto subimos a lo alto del dique, la recompensa fue un paisaje grandioso que se extendía hasta donde alcanza la vista.",  # 1
    "El cielo color carmesí empieza a desvanecerse en colores aún más oscuros.",  # 2
    "Caminamos junto a una playa larga y en forma de arco, con arenas tan lisas como el terciopelo.",  # 3
    "No hay nadie aquí excepto nosotros. El único sonido es el ruido reconfortante de las olas rompiendo contra la orilla.",  # 4
    "La brisa marina me roza suavemente la nariz. Trae un olor dulce que resulta bastante cautivador.",  # 5
    "Así que esto es Moon Beach...",                                            # 6
    "No puedo ocultar del todo el asombro en mis palabras.",                    # 7
    "¿Qué? ¿No te dije que era buena idea?",                                   # 8
    "Yuka lo dice con orgullo.",                                                # 9
    "Es cierto... De camino al distrito comercial, Yuka propuso que subiéramos a este dique, al este de la carretera, para ver esta vista.",  # 10
    "Sí, tenías razón.",                                                        # 11
    "Es cierto... De camino al distrito comercial, Yuka propuso que subiéramos a este dique, al este de la carretera, para ver esta vista.",  # 12
    "“Sí, tenías razón.”",                                                      # 13
    "“¿De verdad lo crees?”",                                                   # 14
    "Sí, tenías razón.",                                                        # 15
    "Lo digo de corazón.",                                                      # 16
    "Es poco probable que veas un atardecer tan hermoso en la ciudad.",         # 17
    "Hace mucho que no me conmovía tanto un paisaje tan impresionante.",        # 18
    "¿De verdad lo crees?",                                                     # 19
    "Sé que ella no esperaba que yo dijera eso.",                              # 20
    "Aunque, para ser sincero, estoy completamente maravillado. Es poco probable que veas un atardecer tan hermoso en la ciudad.",  # 21
    "Hace mucho que no me conmovía tanto un paisaje tan impresionante.",        # 22
    "No hacía falta venir tan lejos para verlo, ¿verdad?",                      # 23
    "Solo es... Eh... me habría sentido derrotado al admitir que esto es “bonito”.",  # 24
    "Supongo que es porque todavía me duele haber perdido esa apuesta en el tenis.",  # 25
    "Vaya, qué poco honesto que eres... Ah, ¡no me digas que todavía te guardas rencor por el partido!",  # 26
    "¿Eh? ¿Qué es eso? ¿Yuka-chan, qué partido?",                              # 27
    "Okuhiko se mete en nuestra conversación.",                                 # 28
    "¡Esto es malo...! No quiero que un tipo como él sepa que Yuka me arrasó por completo.",  # 29
    "Bueno, verás...",                                                          # 30
    "Oye, ¡Yuka! ¡Bajemos a la playa! ¡Será mejor que seguir mirando desde aquí todo el rato!",  # 31
    "Interrumpo su historia rápidamente.",                                      # 32
    "¿Eh!? ¡Espera, Makoto! ¡Antes no te importaba nada...",                   # 33
    "¡Me equivoqué! Al mirarlo de nuevo, es un atardecer precioso, ¿verdad? Eso que dije antes fue mentira. La verdad, esto no se ve en cualquier parte. No, en absoluto.",  # 34
    "Pero...",                                                                 # 35
    "Para asegurarme de que Yuka no objete, tengo que recurrir a la adulación.",  # 36
    "Yuka, gracias. Si no hubieras propuesto subir aquí, es posible que lo hubiéramos pasado por alto. Gracias a ti.",  # 37
    "¿D-De verdad...?",                                                        # 38
    "¡Sí! Además, por fin hace buen tiempo, y como estamos justo junto a la costa, había que ver esto... Todos te estamos agradecidos. ¿Verdad, Okuhiko?",  # 39
    "Eh... S-Sí...",                                                           # 40
    "N-No es que haya hecho nada especial...",                                 # 41
    "Eso dice, pero queda claro que solo está siendo modesta.",                # 42
    "Bueno, no nos quedemos aquí de pie todo el día. ¿Bajamos?",               # 43
    "...Buena idea.",                                                          # 44
    "Yuka recupera su buen humor.",                                             # 45
    "Okuhiko parece querer decir algo, pero como ya cambiamos de tema, parece que no tiene ganas de volver al anterior.",  # 46
    "...La distancia desde lo alto del dique hasta la arena de abajo es como dos tercios de mi estatura.",  # 47
    "A pesar de la altura, Yuka baja a la playa con facilidad.",                # 48
    "Okuhiko y yo la seguimos.",                                                # 49
    "―¡Pero en ese instante!",                                                 # 50
    "Oigo un golpe sordo a mi espalda y me doy la vuelta enseguida.",           # 51
    "En la arena de abajo está Haruka, que ha caído de culo.",                 # 52
    "Parece que falló el aterrizaje y se cayó.",                                # 53
    "Su cara es de confusión... Puede que no entienda qué acaba de pasar.",     # 54
    "Me acerco al lado de Haruka, le tomo la mano y la ayudo a levantarse.",    # 55
    "¿Estás bien?",                                                            # 56
    "Como si nada hubiera pasado, me devuelve una respuesta seca asintiendo.",  # 57
    "Sin embargo, queda claro que Haruka está sin duda avergonzada.",           # 58
    "Se le nota en las mejillas.",                                              # 59
    "...%N...%N...",                                                           # 60
    "Sin darme cuenta, ya me había dado la vuelta.",                           # 61
    "Noto que Haruka es la única que sigue merodeando en lo alto del dique.",   # 62
    "(...¿Eh???)",                                                             # 63
    "Espera, ¿acabo de ayudarla a levantarse?",                                 # 64
    "Entonces, ¿por qué sigue ahí?",                                            # 65
    "Sudo de golpe.",                                                          # 66
    "La cabeza se me llena de confusión y no logro entender la situación.",     # 67
    "Mientras tanto, Haruka se dobla lentamente.",                              # 68
    "Encorva las rodillas y agarra el borde del dique. Por su postura, ya sé lo que va a pasar después.",  # 69
    "“¡Espera!”... Antes de que pueda advertirla, ya está en el aire.",        # 70
    "Y entonces...",                                                           # 71
    "...Haruka pierde el equilibrio y cae de bruces en la playa. Una nube de polvo se levanta sin ruido hacia el vacío.",  # 72
    "(Esta escena...)",                                                        # 73
    "(Esta escena... sin duda... pasó hace unos segundos...)",                  # 74
    "Haruka parece confundida.",                                               # 75
    "Me acerco a su lado, le tomo la mano y la ayudo a levantarse.",            # 76
    "¿Estás bien?",                                                            # 77
    "No puedo ocultar mi sorpresa.",                                            # 78
    "Aunque Haruka hace un gesto breve con la cabeza, queda claro que solo intenta ocultar su propia vergüenza.",  # 79
    "Noto que se le están poniendo rojas las mejillas.",                        # 80
    "Como intentando ocultar su nerviosismo, se levanta rápidamente y pasa a mi lado.",  # 81
    "...Un rato me quedo paralizado en el sitio, atónito.",                     # 82
    "—¿Eso fue déjà-vu? No...",                                                # 83
    "Es el fenómeno por el cual, después de que ocurre un suceso, tienes la ilusión de haberlo experimentado antes.",  # 84
    "Pero definitivamente no fue eso.",                                         # 85
    "Vi a Haruka caer antes de que cayera de verdad.",                         # 86
    "También vi que yo la ayudaba a levantarse antes de que ocurriera de verdad.",  # 87
    "(Entonces, ¿qué demonios fue eso...?)",                                    # 88
    "De pronto miro hacia arriba y veo que el cielo del oeste arde en rojo oscuro.",  # 89
    "Hasta el sonido de las olas que llegan a la orilla se sentía como el estruendo de las olas rompiéndose.",  # 90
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
