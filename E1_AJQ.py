# ------------------------------------------------
#      A L E S S A N D R A      J U A R E Z
# ------------------------------------------------

# e j e r c i c i o    U n o
# Solicitamos temperatura
print("-- CLASIFICACION DE TEMPERATURA --")
temperatura = float(input(">. Ingrese la temperatura en grados Celsius: "))

# Usamos if-elif-else
if temperatura > 35:
    print("-. ¡ Alerta: Calor extremo !")
elif temperatura >= 26:
    print("-. ¡ Hace calooor !")
elif temperatura >= 16:
    print("-. Clima agradable :D ")
elif temperatura >= 6:
    print("-. ¡ Hace frioooo !")
else:
    print("-. ¡ Alerta: Frio extremo !")

