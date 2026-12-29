# -*- coding: utf-8 -*-
"""Aplica la traduccion ES al capitulo L1D1N_4.txt (13 bloques).
Ninguna linea EN lleva secuencias de control: ninguna ES debe llevarlas."""
import sys

PATH = r"C:\Users\Exexd\Desktop\Infinity-PSP-TL\text\chapters-psp-n7\L1D1N_4.txt"

ES = [
    "Vaya, ¿y por qué volvieron todos aquí!?",                                   # 1
    "Yuka entra en la tienda con cara de furia.",                                # 2
    "Parece que por fin ha vuelto tras ir a por su traje de baño al albergue.",   # 3
    "¡Cuando fui a la piscina no había nadie!",                                  # 4
    "¡Mira! ¡Hasta me puse el traje de baño para nada...!",                      # 5
    "Dicho esto, Yuka de pronto se sube la falda para ilustrar su punto.",       # 6
    "Lleva puesto un bikini.",                                                    # 7
    "Una corriente eléctrica me recorre la hipófisis.",                          # 8
    "“¡Es un traje de baño! ¿Qué tiene de especial un traje de baño!?” Intento convencerme de ello.",  # 9
    "Sin embargo... ¡oye, no! ¡Quédate abajo!",                                  # 10
    "E-E... Yu... ka... chan...",                                                 # 11
    "En cuanto Okuhiko dice esto, la sangre mana de su nariz y se desploma.",    # 12
    "Es la primera vez que ve a un hombre desmayarse por un sangrado de nariz...",  # 13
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
