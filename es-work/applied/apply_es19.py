# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D2A_3.txt (91 bloques).
Ninguna linea EN lleva secuencias de control: ninguna ES debe llevarlas."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D2A_3.txt"

ES = [
    "“Aunque pega el sol, aún es principio de primavera, así que con solo el traje de baño estará algo frío para salir.”",  # 1
    "“Si vamos a la piscina, probablemente convenga lanzarse al agua en cuanto lleguemos.”",  # 2
    "...Al menos, eso pensaba yo, pero para mi sorpresa, por fuera hacía un calor engañoso.",  # 3
    "No era un calor de verano, pero hacía una temperatura agradable.",        # 4
    "Puede que los setos que rodean el lugar nos protejan del viento.",        # 5
    "¡Vaya, vaya, qué buen tiempo hace, eh?!",                                  # 6
    "De pronto, Okuhiko, mirando el sol radiante, suelta una frase de cantante de enka.",  # 7
    "En fin, creo que deberíamos darle las gracias a Yuka-chan.",              # 8
    "¿Eh? ...¿Por qué a mí?",                                                  # 9
    "¿No lo dijiste tú por teléfono antes de venir al campamento?",             # 10
    "“¡No olviden traer su traje de baño!”",                                    # 11
    "S-Sí, es verdad...",                                                       # 12
    "Por muy cerca que esté el mar, en esta temporada no se puede nadar en él, así que me extrañó que dijeras eso.",  # 13
    "E-Es verdad...",                                                           # 14
    "Pero ahora todo queda claro. ¡Quién iba a pensar que aquí había una piscina climatizada...!",  # 15
    "...",                                                                      # 16
    "Ya veo. De no haber sido por Yuka, yo tampoco habría traído mi traje de baño, seguro.",  # 17
    "Eso es. ¡Para eso servía!",                                                # 18
    "Pero Yuka, ¿cómo sabías que aquí había una piscina climatizada?",          # 19
    "Bueno... eso es...",                                                       # 20
    "?",                                                                       # 21
    "...No lo sabía.",                                                          # 22
    "¿Eh?",                                                                     # 23
    "¡No sabía que había una piscina climatizada!",                             # 24
    "¿¡Qué!? ¿¡De modo que dijiste “traigan su traje de baño” para nadar en el mar, Yuka!?",  # 25
    "Bueno... Como aquí está bastante al sur, di por hecho que ya estaría abierta la temporada de playa...",  # 26
    "¡Jajajajajajá♪!",                                                          # 27
    "¿De qué te ríes?",                                                         # 28
    "Oye, Yuka, ¿no sabías que la temperatura del mar tarda uno o dos meses más que la del aire en subir?",  # 29
    "¿Eh? ...¿E...es así?",                                                    # 30
    "¡Sí! Es decir, ahora mismo el mar está en su momento más frío del año!",  # 31
    "Vaya, qué bien informada estás, Saki-chan.",                               # 32
    "Izumi-san la elogia casi como si fuera una niña.",                        # 33
    "Meterse en el mar en esta temporada es suicida.",                          # 34
    "Saki lo añade con aire de orgullo, halagada por los elogios de Izumi-san.",  # 35
    "Bueno, de todas formas, al final todo salió bien...",                      # 36
    "Así que estoy agradecido con Yuka-chan.",                                 # 37
    "Mientras sepeina el largo pelo, Okuhiko le lanza a Yuka una mirada seductora.",  # 38
    "Ah... los rayos del sol nos bañan con su luz... ¡Mi alma arde en llamas!",  # 39
    "Tras decir estas tonterías, extiende los brazos y eleva el rostro al cielo...",  # 40
    "Pues nada, ¡adiós, amigos!",                                               # 41
    "Okuhiko nos deja esas palabras y, de pronto, sale corriendo hacia la piscina y se lanza al agua...",  # 42
    "...Con un “magnífico” trompo de barriga...",                               # 43
    "Con un “ploc” doloroso, un vistoso salpicón salta al aire.",              # 44
    "Se lanzó como una escolar que no sabe nadar.",                            # 45
    "Eso sí, sin nada del encanto de una niña... ni el más mínimo rastro de él.",  # 46
    "De pronto miro el reloj analógico de la pared del hotel: las agujas marcan exactamente el mediodía.",  # 47
    "El tiempo sigue tan bueno como siempre.",                                  # 48
    "Los demás se han esparcido por la piscina, haciendo cada uno lo que le apetece y divirtiéndose.",  # 49
    "Ahora bien, yo...",                                                        # 50
    "Tengo sed",                                                                # 51
    "Quiero nadar a lo loco",                                                   # 52
    "Tengo ganas de bajar el tobogán",                                          # 53
    "Bucear como un delfín",                                                    # 54
    "Con sed, me dirijo a la cafetería a por algo de beber.",                  # 55
    "De camino, veo a Saki tumbada en una tumbona.",                           # 56
    "Tenía ganas de nadar a lo loco.",                                          # 57
    "No sé por qué, pero todo el cuerpo me urgía a hacerlo.",                   # 58
    "¿Será por la primavera...?",                                               # 59
    "Sea cual sea la razón, creo que ahora entiendo lo que Okuhiko quiso decir con “mi alma arde en llamas”.",  # 60
    "Me lanzo enseguida al agua.",                                              # 61
    "Sin frenar el impulso del salto, salgo a la superficie y empiezo a dar crol.",  # 62
    "El agua fluye suavemente de mi cabeza a las puntas de los pies.",          # 63
    "Nado de un extremo al otro y, sin respirar, hago un giro rápido...",       # 64
    "Hasta yo me sorprendo de lo ligero que está mi cuerpo.",                   # 65
    "Es como si deslizara suavemente sobre la superficie del agua.",            # 66
    "¡Pujááá!",                                                                # 67
    "Al volver al punto de salida, suelto un gran resoplido.",                 # 68
    "Cuando alzo casualmente la vista, veo a alguien mirándome desde el borde alto de la piscina.",  # 69
    "De pronto, me dan ganas de bajar el tobogán.",                            # 70
    "Seguro que lo vi justo al lado de la piscina.",                            # 71
    "De pequeño, me encantaba.",                                                # 72
    "Aquellos tiempos... cuando aún podía vivir sin pensarlo demasiado...",     # 73
    "...Cuando solo pensaba en pasármelo bien...",                              # 74
    "...Cuando creía que de grande podría con todo...",                        # 75
    "Ese yo de entonces me produce una nostalgia inmensa...",                  # 76
    "...¡Vale! Con espíritu infantil, ¡me lanzo al tobogán!",                   # 77
    "Menos mal que ahora no hay niños por aquí.",                               # 78
    "Si los hubiera, me habría dado demasiada vergüenza intentarlo.",          # 79
    "...Por fin llego al tobogán.",                                             # 80
    "Por ahora, me convierto en delfín...!",                                    # 81
    "Hondo respiro y me lanzo a la piscina.",                                   # 82
    "Apenas logro evitar tocar el fondo en el último instante y nado hacia el extremo opuesto.",  # 83
    "...",                                                                      # 84
    "Del boca me escapan burbujas de aire.",                                    # 85
    "Manteniendo la respiración, intento llegar al otro lado sin respirar.",    # 86
    "...¡Lo logré!",                                                           # 87
    "Salgo a flote.",                                                          # 88
    "¡¡¡Chof!!!",                                                                # 89
    "¡Aaaah!",                                                                  # 90
    "Cuando la cara sale del agua, me trago un gran bocanada de aire fresco.",  # 91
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
