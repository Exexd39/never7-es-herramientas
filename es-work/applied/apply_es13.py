# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D1N_3.txt (101 bloques).
Solo el bloque 3 replica el codigo EN (%K)."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D1N_3.txt"

ES = [
    "Todos huimos de vuelta a Lunabeach.",                                     # 1
    "Desde que llegamos hace media hora, no he dejado de pensar en “eso”...",   # 2
    "“La caída de Haruka en Moon Beach”, “La falta de arroz”... y esta vez...%K “El terremoto y la caída de Izumi-san a la piscina.”",  # 3
    "“Viene un terremoto”. ...A nadie le importó lo que dije allí.",           # 4
    "Ahora mismo están absortos en una conversación sobre otra cosa.",         # 5
    "¡Menos mal♪! Por un momento pensé que estábamos acabados...",             # 6
    "Pensé que el guardia atraparía a Izumi-san, que se había quedado atrás...♪",  # 7
    "Si Haruka-san no hubiera tenido la presencia de mente, ¡ahora estaríamos todos atrapados♪!",  # 8
    "A nadie se le habría ocurrido quitarle el sombrero a ese guardia〜♪",     # 9
    "Normalmente tampoco habrían notado que llevaba una peluca debajo♪",       # 10
    "Y luego Haruka-san lo lanzó al centro de la piscina♪",                    # 11
    "Todavía recuerdo la cara de ese guardia...♪",                             # 12
    "¡Ja, ja, ja, ja, ja, ja, ja...!♪",                                       # 13
    "Haruka se esfuerza por no alterarse, pero se le nota claramente el rubor en la cara.",  # 14
    "En ese momento...",                                                       # 15
    "¿Eh? ¿Qué pasa, Makoto-kun?",                                             # 16
    "...De pronto, Saki dice esto, al notar mi cambio de comportamiento.",      # 17
    "No... es que...",                                                         # 18
    "¿Estás pensando en algo?",                                                # 19
    "Podría decirse que sí...",                                                # 20
    "¿Mm?",                                                                    # 21
    "¿Cómo decirlo... Hace un rato... experimenté un fenómeno inusual...",     # 22
    "¿Un fenómeno... inusual?",                                                # 23
    "Mmm... ¿cómo se lo explico?",                                             # 24
    "Decir con franqueza: “Tuve una premonición”.",                            # 25
    "Expresarlo en términos más vagos.",                                        # 26
    "Si tuviera que resumirlo en una palabra... fue una “premonición”.",       # 27
    "Se lo digo así, con franqueza.",                                          # 28
    "No sé por qué, pero de pronto me he dado el poder de recibir premoniciones.",  # 29
    "Cómo piense en cómo explicar este fenómeno, la única forma que se me ocurre de expresarlo es: “me he dado el poder de recibir premoniciones”.",  # 30
    "De alguna manera, pude predecir el futuro...",                            # 31
    "Murmuro esto vagamente.",                                                  # 32
    "No sé por qué, pero de pronto me he dado el poder de recibir premoniciones.",  # 33
    "Cómo piense en cómo explicar este fenómeno, la única forma que se me ocurre de expresarlo es: “me he dado el poder de recibir premoniciones”.",  # 34
    "¿¡Qué???",                                                               # 35
    "Okuhiko me mira con una sonrisa burlona.",                                # 36
    "Sí... ¿no lo dije antes? Antes de que Izumi-san cayera a la piscina... dije “viene un terremoto”...",  # 37
    "Ah... dicho esto...",                                                     # 38
    "Además, esta tarde de algún modo ya sabía que la tienda no tenía arroz...",  # 39
    "Mmm...",                                                                  # 40
    "No lo dije antes, pero también supe que Haruka iba a caer en Moon Beach...",  # 41
    "¿Eh...?",                                                                 # 42
    "Vaya, vaya, ¿es esta tu idea de broma, Ishihara?",                         # 43
    "Okuhiko me mira con una mirada afilada y penetrante.",                    # 44
    "¿O acaso intentas engañarnos?",                                            # 45
    "¡Idiota! ¡De qué me serviría hacer algo así!",                            # 46
    "¿Por qué ibas a decir tanta bobada si no quieres sacar nada de ello?",    # 47
    "Es decir, solo nos burlas para tu sádico entretenimiento...",             # 48
    "¿...Qué?",                                                               # 49
    "Después de todo, hoy es el Día de los Inocentes...",                      # 50
    "No pensaba que aún seguías esa costumbre obsoleta.",                      # 51
    "¡No! ¡No es eso! ¡Esto no es una broma del Día de los Inocentes, maldita sea!",  # 52
    "Sí, sí... ya entiendo, ya entiendo...",                                   # 53
    "¡Tonterías! ¡Claramente no me crees!",                                    # 54
    "En serio, sí. Intentaré creerte.",                                        # 55
    "Entonces, gran maestro Ishihara. ¿Puedes predecir los eventos de mañana?",  # 56
    "E-Eso...",                                                               # 57
    "¿Eh? Con todo respeto, ¿no debería saberlo usted, profesor?",             # 58
    "...",                                                                     # 59
    "En ese caso, ¿qué tal algo que pasará en una hora... no, en un minuto...?",  # 60
    "...",                                                                     # 61
    "¿¡Eh!? ¿Acaso ni siquiera eso puedes predecirlo?",                        # 62
    "...N-No creo que funcione así...",                                        # 63
    "¡Ja, ja, ja, ja, ja, ja, ja, ja!♪",                                       # 64
    "¿Ves? Exactamente como pensé.",                                            # 65
    "No me importa que intentes engañarnos, pero no tiene gracia que uses una mentira tan débil.",  # 66
    "Es de esa clase de cosa que ni un niño se dejaría engañar...",            # 67
    "Pero espera un momento...",                                                # 68
    "No creo que pudiera haber mentido sobre el arroz y el terremoto...",       # 69
    "Por suerte, Saki sale en mi defensa.",                                    # 70
    "Sin embargo...",                                                          # 71
    "Eso no es así, Saki-chan...",                                             # 72
    "???",                                                                    # 73
    "Esta tarde, cuando vinimos por primera vez, ¿qué dijiste, Kurumi-chan?",   # 74
    "Creo que fue: “Hoy vino un grupo de turistas a comer...”",                # 75
    "Sí, lo dije...",                                                          # 76
    "De esas palabras, Ishihara probablemente dedujo: “Deben haber usado una cantidad enorme de arroz.”",  # 77
    "Entonces... ¿y el terremoto...?",                                         # 78
    "Ese casi no necesita explicación.",                                       # 79
    "Simplemente porque “la primera persona en notar el inicio del terremoto fue Ishihara”...",  # 80
    "¿Eh?",                                                                    # 81
    "Ja, ja. ¿Intentas fingir demencia?",                                      # 82
    "En resumen, cuando Ishihara gritó “viene un terremoto”, ya había empezado.",  # 83
    "Estábamos todos concentrados en el juego de Izumi-san y Kurumi-chan, así que no lo notamos...",  # 84
    "Pero si Ishihara no lo estaba, quizá sintió un pequeño temblor que nosotros no... En otras palabras, las réplicas iniciales.",  # 85
    "Naturalmente, si notas las réplicas iniciales, es fácil predecir la llegada del temblor principal.",  # 86
    "Mmm...",                                                                  # 87
    "Ya lo entiendo...",                                                       # 88
    "Así que eso fue lo que pasó...",                                          # 89
    "Ishihara... ¿no sería mejor que confesaras ahora?",                       # 90
    "No digo nada.",                                                           # 91
    "No, ya no tenía ganas de decir nada.",                                    # 92
    "No hay nada más deprimente que no te crean cuando dices la verdad.",      # 93
    "Me siento como un sospechoso inocente acusado de asesinato.",             # 94
    "(No es que hayan perdido la fe en mí, así que supongo que está bien...)",  # 95
    "Aun así, esto la baja.",                                                  # 96
    "En ese momento...",                                                       # 97
    "Uf... qué refrescante♪",                                                 # 98
    "Izumi-san regresa con nosotros tras acabar la ducha.",                    # 99
    "Tengo fresas en el refrigerador, ¿alguno quiere?",                       # 100
    "Al final, el tema de mis premoniciones se olvida rápidamente...",        # 101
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
