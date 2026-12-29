# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D3A_1.txt (109 bloques).
Ninguna linea EN lleva secuencias de control: ninguna ES debe llevarlas."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D3A_1.txt"

ES = [
    "La fresca luz de la mañana se cuela dentro.",                             # 1
    "Por una vez, me levanto con expectación.",                                 # 2
    "No podía dejar de pensar en lo que Haruka iba a hacer.",                   # 3
    "¿Cumplirá o no su promesa conmigo?",                                       # 4
    "Al entrar en la sala de estar, Yuka y Kurumi ya estaban allí. Había tostadas sobre la mesa.",  # 5
    "Buenos días.",                                                              # 6
    "Ah, Makoto. Buenos días.",                                                  # 7
    "¡Hola, Onii-chan!",                                                        # 8
    "Vaya, hoy sí que hay algo comible.",                                        # 9
    "¿Qué es lo que supone eso?",                                               # 10
    "N-Nada... en fin, ¿de dónde salió esto?",                                  # 11
    "Lo preparó Onee-chan. ¡Al final lo que hace falta son hermanas, qué quiero que te diga!",  # 12
    "Con qué buen humor hablas.",                                                # 13
    "Pues claro. Venga, comamos y nos vamos.",                                  # 14
    "¿Eh? ¿A-dónde?",                                                           # 15
    "¡A tenis, por supuesto!",                                                   # 16
    "Ah, no te lo dije, pero ese es el plan de hoy.",                            # 17
    "No, eso no puedo...",                                                      # 18
    "¿Qué? Son órdenes de la líder del grupo, ¿eh?",                             # 19
    "¿Tampoco le dijiste a Haruka que va?",                                      # 20
    "¿Q-Qué? ¿Por qué de pronto esa cara de susto?",                            # 21
    "Haruka-san todavía no se ha levantado. Lo mismo que Okkun.",               # 22
    "Ya-Ya veo...",                                                             # 23
    "Kurumi tiene mucha hambre. ¿Ya comemos?",                                 # 24
    "Tienes razón. ¡Buen provecho〜!",                                            # 25
    "Ah, b-buen provecho......",                                                 # 26
    "Nos pusimos a comer las tostadas. Pero como yo estaba preocupado por Haruka, no le sentía sabor a nada.",  # 27
    "Cuando casi había terminado, Haruka entró corriendo en la sala de estar.",  # 28
    "Detrás de ella se precipita Okuhiko.",                                      # 29
    "¿Promesa? ¿Qué promesa?",                                                  # 30
    "...Hoy voy a pescar.",                                                      # 31
    "¿Pescar? Perfecto. Yo te enseño. Vamos juntos, ¿verdad?",                  # 32
    "Esperad. El plan de hoy es tenis.",                                         # 33
    "¿Eh? ...¿Tenis?",                                                          # 34
    "Haruka, hoy no te voy a dejar decir “yo paso”. Es una orden de la líder del grupo.",  # 35
    "Haruka me mira con expresión de apuro.",                                    # 36
    "Cierto, Haruka-chan. Como estaba previsto, jugamos al tenis. La pesca es cosa de viejos.",  # 37
    "Hice una promesa...",                                                      # 38
    "Da igual, cancela esa promesa.",                                           # 39
    "¡Tengo que cumplir la promesa pase lo que pase...!",                        # 40
    "......!",                                                                   # 41
    "Es algo que demuestra que nos tenemos mutua confianza.",                    # 42
    "Haruka...",                                                                # 43
    "Tengo que cumplir la promesa pase lo que pase...",                          # 44
    "Haruka-san, ¿con quién hiciste esa promesa?",                              # 45
    "Fue...",                                                                    # 46
    "“...Conmigo.”",                                                             # 47
    "“..............”",                                                          # 48
    "...Conmigo.",                                                              # 49
    "¿Eh?",                                                                     # 50
    "........",                                                                   # 51
    "Haruka y yo vamos a pescar hoy. No vamos a jugar al tenis.",               # 52
    "¿P-Por qué dice eso Ishihara? ¿Es verdad, Haruka-chan?",                    # 53
    "Sí.",                                                                       # 54
    "..............",                                                             # 55
    "Yo guardaba silencio. Haruka me estaba mirando. Desvíe la mirada.",         # 56
    "“Conmigo”. Esas palabras deberían salirme sin esfuerzo de la boca... pero no salen.",  # 57
    "Mis propias palabras, “tú también confías en mí”, me atraviesan el corazón.",  # 58
    "¿No será... con... Onii-chan?",                                             # 59
    "Kurumi se percata de que la mirada de Haruka está puesta en mí.",           # 60
    "Me preparo.",                                                              # 61
    "Sí... conmigo.",                                                           # 62
    "Haruka y yo vamos a pescar hoy. No vamos a jugar al tenis.",               # 63
    "¿P-Por qué dice eso Ishihara? ¿Es verdad, Haruka-chan?",                    # 64
    "...Sí.",                                                                   # 65
    "Así que nos vamos. Lo siento, Yuka, pero nos toca ignorar tus órdenes.",    # 66
    "Bueno, da igual. La líder no es una dictadora, al fin y al cabo.",          # 67
    "Espera un momento, Yuka-chan. No puedes dejarlos así de fácil. Ishihara, ¿todavía no lo entiendes? La base de este seminario son las actividades grupales, ¿verdad?",  # 68
    "Tú no tienes derecho a decir eso.",                                          # 69
    "¿Qué...!?",                                                                # 70
    "Salí de la sala de estar.",                                                 # 71
    "Haruka vino rápidamente tras de mí.",                                       # 72
    "Sin embargo, Okuhiko no se separó de los talones de Haruka.",              # 73
    "Espera, Haruka-chan. ¿Qué pasó entre tú e Ishihara?",                       # 74
    "...Hicimos una promesa.",                                                   # 75
    "Eso no es una respuesta. ¿Qué pasó entre tú e Ishihara ayer?",             # 76
    "No te lo voy a contar.",                                                    # 77
    "¿Por qué no?",                                                             # 78
    "Es asunto de Makoto y mío... A ti no te incumbe, Okuhiko.",                 # 79
    "¡Haruka-chan...!",                                                         # 80
    "En ese momento entró Saki cargando una cesta.",                             # 81
    "Echa un vistazo a Okuhiko mientras la deja sobre la mesa. Esta mañana tenía cierto punto alegre.",  # 82
    "¡Buenos días, todos! ¡Gracias por preocuparse ayer!",                      # 83
    "La voz desenfadada de Saki terminó con nuestra discusión, dejándonos con la boca abierta.",  # 84
    "¿Qué pasa? ¿Por qué todos callados? ¿Eh? ¿Yo? Me dieron el alta de la clínica. Dijeron que solo tenía que pasar una noche, ¿verdad?",  # 85
    "Ah, Saki, no es eso...",                                                   # 86
    "¿Eh? ¿Qué? ¿Qué de mí?",                                                  # 87
    "No... no va de ti, Saki...",                                                # 88
    "Oye, ¿qué es eso, Saki-san?",                                              # 89
    "Señalada la cesta, Saki le echó una miradita rápida a Okuhiko, algo turbada.",  # 90
    "Eh, Okuhiko-kun. Un poco, me animé a preparar esto... ¿qué te parece?",     # 91
    "Abre la cesta: dentro había unos pequeños sándwiches alineados con esmero.",  # 92
    "Guau, qué lindo〜. ¿Saki-san, esto es para Okkun?",                          # 93
    "¿Eh? Es que... me animé y lo hice, solo eso...",                            # 94
    "Míralo, Okkun. Qué suertudo eres, ¿eh?",                                   # 95
    "Qué gran cosa, Saki-chan. Sabes exactamente lo que me gusta.",             # 96
    "Ah, eh, bueno... ¿qué hago yo...",                                          # 97
    "Estoy feliz.",                                                             # 98
    "Me quedé mirando sin poder decir nada, aturdido.",                          # 99
    "De pronto, Haruka me agarra de la mano. Miro sorprendido y ella tira con fuerza.",  # 100
    "Me saca afuera sin siquiera cruzar la mirada con Saki. Okuhiko intenta apresuradamente ir tras nosotros.",  # 101
    "En ese momento, la mano de Saki se enredó en el brazo de Okuhiko.",        # 102
    "Okuhiko-kun, ¿no te apetece ir a tenis? Tengo reservada la cancha.",       # 103
    "...S-Sí, genial. La pesca es cosa de viejos, no me va.",                   # 104
    "¿Eh? ¿Pesca?",                                                             # 105
    "Ah, nada. Qué gran cosa eres, Saki-chan. ¿Sabías que me gusta el tenis?",  # 106
    "Escuché la voz de Okuhiko, que solo sonaba a rencor, y sonreí entre dientes.",  # 107
    "¡Qué te pases!",                                                           # 108
    "Vaya, qué bien se siente. Parece que el karma existe después de todo...",   # 109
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
