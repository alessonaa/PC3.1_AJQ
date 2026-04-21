# ------------------------------------------------
#      A L E S S A N D R A      J U A R E Z
# ------------------------------------------------

# e j e r c i c i o    S e i s
print(" -- Soporte Tecnico -- ")
print(" ")
# Si la computadora enciende.
enciende = input(">. ¿La computadora enciende?: ")
# Si escucha pitidos al encender.
pitido = input(">. ¿Se escuchan pitidos al encender la pc?: ")
# Si el monitor muestra imagen.
imagen = input(">. ¿El monitor muestra imagen?: ")
# D I A G N O S T I C O
if enciende == "no":
    print ("Diagnostico: Verificar conexion electrica")
else:
    if pitido == "si":
        print("Diagnóstico: Detectamos problema de hardware.")
    else:
        if imagen == "no":
            print("Diagnóstico: Problema en tarjeta gráfica.")
        else:
            print("Diagnóstico: La computadora esta en buen estado.")
