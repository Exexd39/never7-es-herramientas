# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D1N_6.txt (73 bloques).
Ninguna linea EN lleva secuencias de control: ninguna ES debe llevarlas.
Guion largo: se usa U+2015 (―), jamas U+2014 (—), ausente en la fuente."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D1N_6.txt"

ES = [
    "Decidimos caminar por Moon Beach en lugar de la carretera asfaltada.",      # 1
    "Como fui el último en salir de la tienda, voy detrás de los demás.",       # 2
    "Al frente van Yuka y Saki, que charlan animadamente de viejas anécdotas.",   # 3
    "Okuhiko, fiel a su naturaleza de cazafaldas, mira una y otra vez el perfil de Haruka mientras intenta sacarle conversación.",  # 4
    "...Justo entonces, dejo de caminar.",                                       # 5
    "En la playa, encuentro un grupo de luces: luciérnagas de mar.",             # 6
    "Cada vez que rompe la ola, las luces azules, más vivas que el neón, se extienden sin esfuerzo mar adentro...",  # 7
    "Sobre la negra y lustrosa superficie del mar, la luz de la luna se mecía.",  # 8
    "La danza frenética de las luces azules y el vaivén de la luna...",          # 9
    "Aquella escena fantástica me dejó sin aliento.",                           # 10
    "La brisa marina era cálida, cosa inaudita para una noche de abril...",      # 11
    "Podría quedarme mirando esto para siempre, pero mientras contemplo, los demás se alejan más y más de mí.",  # 12
    "Miro el mar y vuelvo a dar pasos hacia adelante.",                          # 13
    "A los pocos pasos, otra fuente de luz entra en mi campo de visión.",       # 14
    "Una luz fría y punzante...",                                               # 15
    "―¿Qué será?",                                                              # 16
    "Tambaleante, como si me llamara, camino hacia la fuente de luz.",           # 17
    "Estaba tirada sobre la arena empapada por las olas.",                      # 18
    "Me agacho y recogo la luz...",                                              # 19
    "―!!!",                                                                     # 20
    "Es... esa... “campanilla”...",                                             # 21
    "De pronto, un escalofrío me recorre la espalda.",                          # 22
    "Se me eriza todo el cuerpo y mi corazón salta desbocado.",                  # 23
    "(Es... imposible...)",                                                     # 24
    "Esto es... esto es... definitivamente lo que vi en ese sueño...",           # 25
    "En mi palma, la sensación helada del metal...",                            # 26
    "Un cordón de un carmesí apagado...",                                       # 27
    "...¡No hay duda!",                                                         # 28
    "¡Pero por qué diablos está aquí!?",                                        # 29
    "He visto algo que no debía ver... Me invade un agudo sentimiento de culpa.",  # 30
    "Tengo que ocultar esta verdad.",                                           # 31
    "―¡Ahora mismo!",                                                           # 32
    "Aterrorizado, tiemblo mientras lanzo la campanilla al mar.",               # 33
    "Quería huir de esta realidad lo antes posible.",                          # 34
    "La campanilla dibuja un arco antes de hundirse en el mar negro...",        # 35
    "Mi cuerpo no deja de temblar.",                                            # 36
    "Una escena cruza mi mente...",                                             # 37
    "―La pesadilla desesperanzadora de esta mañana...",                         # 38
    "Me sacudo la cabeza para borrar aquella imagen.",                          # 39
    "(No puede ser... que eso vaya a pasar...)",                                # 40
    "(De ninguna manera... de ninguna manera...)",                              # 41
    "Repito esas palabras una y otra vez como un hechizo, para convencerme.",   # 42
    "(Solo se le parecía... a la campanilla de ese sueño...)",                  # 43
    "(No, aunque fuera la misma campanilla, ¿y qué...?)",                       # 44
    "(No hay nada que temer, ¿verdad...?)",                                    # 45
    "Corro por la playa como un poseído.",                                      # 46
    "No puedo parar.",                                                          # 47
    "Aunque la arena me traba los pies, sigo corriendo.",                       # 48
    "El triste sonido de la campanilla resuena en mi cabeza...",                # 49
    "Al llegar a mi cuarto, me tiro en la cama, me cubro con las sábanas y cierro los ojos.",  # 50
    "Quiero dormirme ya...",                                                    # 51
    "Mañana por la mañana, seguro que me habré olvidado de todo.",             # 52
    "Sin embargo, el latido fuerte de mi corazón en los oídos me impide dormir.",  # 53
    "(¿Y si todos los sucesos extraños que he vivido hoy fueran realmente premoniciones...?)",  # 54
    "(En ese caso... ¿ese sueño fue... un sueño profético?)",                   # 55
    "Por hablar en hipótesis, digamos que es verdad. Entonces, ¿quién era... la chica de mi sueño?",  # 56
    "―¿Yuka?",                                                                 # 57
    "―¿Haruka?",                                                               # 58
    "―¿Saki?",                                                                 # 59
    "―¿Kurumi?",                                                               # 60
    "―¿Izumi-san?",                                                             # 61
    "¿Cuál de esas cinco era...?",                                              # 62
    "Sábado 6 de abril― ¿cuál de ellas... va a... morir...?",                    # 63
    "―¡No!",                                                                   # 64
    "¿Por qué diablos pienso semejantes barbaridades...!?",                     # 65
    "Estoy mal de la cabeza...",                                                # 66
    "Pienso esto solo porque me pasaron tres o cuatro cosas raras de casualidad...",  # 67
    "¡Claro! ¡Es pura casualidad!",                                             # 68
    "Todo no es más que una simple casualidad...",                              # 69
    "Una simple... casualidad...",                                              # 70
    "...",                                                                      # 71
    "La noche se sintió enormemente larga.",                                    # 72
    "Por fin me dormí cuando empezaba a aclarar el cielo...",                   # 73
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
