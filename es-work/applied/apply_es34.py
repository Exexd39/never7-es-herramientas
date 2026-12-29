# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D3N_1.txt (106 bloques).
Ninguna linea EN lleva secuencias de control: ninguna ES debe llevarlas.
Bloques 8/9 y 66/67 son opciones de eleccion."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D3N_1.txt"

ES = [
    "Llegué a casa de Saki, pero como era de esperar, aunque llamé al timbre Saki no salió.",  # 1
    "Decidí probar a gritar.",                                                  # 2
    "¡Holaaa, Sakiii!",                                                          # 3
    "¡Sakiiiii!",                                                                # 4
    "¡Sakiiii!",                                                                 # 5
    "¡Saki-chaaaan!",                                                            # 6
    "Sin respuesta. Mierda, ¿qué hago...?",                                     # 7
    "Mejor lo dejo estar.",                                                      # 8
    "Colarse.",                                                                  # 9
    "No hay remedio. Tendré que dejar a Saki e ir con los demás al baile de la valentía.",  # 10
    "Hecha la decisión, empiezo a rodear el edificio para echar un vistazo.",    # 11
    "Voy dando tumbos buscando una entrada cuando...",                           # 12
    "!!",                                                                        # 13
    "¿Qué haces ahí? ¡Llamo a la policía!",                                     # 14
    "Saki asoma la cabeza por la puerta trasera.",                               # 15
    "¡Espera un momento! ¡Tengo algo que contarte!",                            # 16
    "¡Pues yo no!",                                                              # 17
    "Saki me da un “hmph” e intenta cerrar la puerta de golpe.",                # 18
    "Justo antes de que se cierre, le agarro del brazo y la tiro hacia mí a la fuerza.",  # 19
    "¡No me toques!",                                                           # 20
    "Oye... ¿cómo sabías que Haruka era un clon?",                              # 21
    "........",                                                                   # 22
    "Tiene algo que ver con lo de ayer, ¿verdad?",                               # 23
    "........",                                                                   # 24
    "Me refiero a lo del mar. Lo recuerdas, ¿no?",                               # 25
    "........",                                                                   # 26
    "¿Qué pasó?",                                                                # 27
    "Todavía lo tenía... por eso...",                                            # 28
    "¿Lo tenía?",                                                                # 29
    "¡Por eso se lo quité de las manos!",                                        # 30
    "¿Qué es “eso”?",                                                             # 31
    "........",                                                                   # 32
    "¡Oye, Saki!",                                                               # 33
    "Intento seguir apretando mientras le sacudo los hombros.",                  # 34
    "Pero entonces...",                                                          # 35
    "¡¡No!!",                                                                    # 36
    "...Saki se sacude mi brazo y huye hacia el interior de la casa de veraneo.",  # 37
    "Iba a perseguirla al instante y a tirar de la puerta trasera, pero entonces...",  # 38
    "Un gruñido leve y un dolor agudo recorren mi pantorrilla.",                # 39
    "¡¡Ay!!",                                                                    # 40
    "Miro y veo que el culpable es un perro algo sucio. Un cachorro diminuto, de seguro no tiene más que unos meses.",  # 41
    "Maldito, ¡quítate de encima!",                                              # 42
    "A duras penas logro despegar al cachorro de mi pierna.",                     # 43
    "Cuando se ve descubierto, suelta un gruñido extrañamente tierno.",           # 44
    "Da la sensación de que no va a moverse ni un paso, así que no puedo entrar en la casa.",  # 45
    "¡Canalla!",                                                                 # 46
    "El cachorro y yo seguimos mirándonos fijamente... pero al final, perdí yo.",  # 47
    "No sirve de nada enfadarse con un perro tan pequeño.",                      # 48
    "Maldita sea, si lo sabía acabaría así, mejor habría ido al baile de la valentía...",  # 49
    "Reniego para mis adentros y, mientras calmo al perro, me escapo por el patio trasero.",  # 50
    "Al volver al albergue, me quedé reflexionando a solas.",                    # 51
    "(¿Saki y Haruka... de qué discutieron en el espigón ayer...?)",             # 52
    "(¿Qué diablos es “eso”?)",                                                   # 53
    "De pronto, la cesta destrozada de la mesa salta a mis ojos.",                # 54
    "La cesta de Saki, hecha jirones.",                                          # 55
    "Recordé la imagen de Saki pisoteando la cesta en su ira.",                  # 56
    "La cesta, eh...",                                                           # 57
    "(...)",                                                                     # 58
    "(...)",                                                                     # 59
    "(...)",                                                                     # 60
    "¿Cuánto tiempo habrá pasado...?",                                           # 61
    "Cuando me despierto, estoy en mi cuarto, acostado, con la cesta en la mano.",  # 62
    "Está hecha un desastre, pero...",                                           # 63
    "Esto... ¿se podrá arreglar...?",                                            # 64
    "A lo mejor debería arreglar la cesta y devolvérsela a Saki...",              # 65
    "Repararla y devolvérsela.",                                                 # 66
    "No puedo repararla.",                                                       # 67
    "(¡Vale! Será difícil, pero lo intento!)",                                   # 68
    "Empiezo a reparar la cesta rota de Saki.",                                  # 69
    "Para mí, era un paso para intentar convencer a Saki.",                       # 70
    "Cuando Saki vea la cesta arreglada, seguramente...",                          # 71
    "Vaya, gracias. Es mi cesta preferida; me alegra que la arreglaras. La verdad es que no sabía qué hacer con ella. Eres muy habilidoso, Makoto-kun.",  # 72
    "No, no fue para tanto.",                                                    # 73
    "No, este tipo de cosas no tienen precio.",                                  # 74
    "¿De verdad? Este tipo de cosas hay que cuidarlas.",                          # 75
    "Muy bien lo sé yo... Y pensar que ayer te dije todo eso... Lo siento mucho.",  # 76
    "Entendido. No pasa nada...",                                                # 77
    "...Es lo que debería pasar.",                                               # 78
    "Aunque habría que pedirle perdón primero. Después, seguro que no pasa de una suave regañina. Soy un genio... sí, sí.",  # 79
    "Sin embargo, quizá no fue tan buena idea. En vez de arreglar la cesta, parece que solo estoy empeorando los daños.",  # 80
    "Que se joda... Cuando iba a guardar la cesta, Kurumi entra de pronto en el cuarto.",  # 81
    "Intento esconder la cesta a toda prisa... pero es tarde.",                  # 82
    "Con gran curiosidad, Kurumi se acerca. Qué se le va a hacer. Le cuento lo que pasa.",  # 83
    "...Aunque igual parezco un poco presumido...",                              # 84
    "¡Onii-chan, qué grande!",                                                   # 85
    "¿Eh?",                                                                     # 86
    "¡A Kurumi le ha encantado!",                                                # 87
    "¿D-De verdad?",                                                             # 88
    "Esto le importa muchísimo a Saki-san. Kurumi lo entiende. Pero Onii-chan, así solo lo estás rompiendo más.",  # 89
    "...Es verdad.",                                                             # 90
    "Pues vale. Ya que Kurumi valora tu intención, ella misma lo arreglará.",    # 91
    "Está bien, Kurumi. No tienes por qué...",                                   # 92
    "Lo hago yo. Déjame. Quiero hacerlo.",                                       # 93
    "¿Por qué?",                                                                # 94
    "Porque... Kurumi le tiene lástima a Saki-san.",                             # 95
    "¿Le tienes lástima...? Pero Kurumi, antes Saki fue la que te empujó, ¿verdad?",  # 96
    "Por eso Kurumi le tiene lástima. No lo entiendes. No fue algo que quiera hacer.",  # 97
    "¿Eh?",                                                                     # 98
    "¡Ay, ya! En fin, ¡Kurumi se queda con esto!",                               # 99
    "Kurumi me lanza una mirada mientras me quedo aturdido y se lleva la cesta.",  # 100
    "Me preocupaba si Kurumi podría arreglarla o no, pero desde luego no creo que yo hiciera mejor que ella.",  # 101
    "Decidí dejar la cesta en manos de Kurumi y me dormí...",                    # 102
    "Pues sí, un poco imposible parece...",                                      # 103
    "Renuncié a reparar la cesta.",                                              # 104
    "(Pero qué tarde se están quedando todos en volver.)",                       # 105
    "Pensando en esto, me quedé dormido otra vez...",                            # 106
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
