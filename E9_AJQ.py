# ------------------------------------------------
#      A L E S S A N D R A      J U A R E Z
# ------------------------------------------------

# e j e r c i c i o    N u e v e
print(" -- Clasificacion de Tickets -- ")
print(" ")
# Preguntar el área del problema
area = input(">. Ingrese el área del problema (software, hardware, red): ")
# Preguntar la gravedad del problema
gravedad = input(">. Ingrese la gravedad del problema (alta, media, baja): ")
# Clasificar prioridad
if area == "software" and gravedad == "alta":
    print("> Ticket: Prioridad critica.")
elif area == "software" and gravedad == "media":
    print("> Ticket: Prioridad alta. Resolver en menos de 24 horas.")
elif area == "hardware" and gravedad == "alta":
    print("> Ticket: Prioridad critica. ")
elif area == "hardware" and gravedad == "media":
    print("> Ticket: Prioridad alta.")
elif area == "red" and gravedad == "alta":
    print("> Ticket: Prioridad crítica.")
elif area == "red" and gravedad == "media":
    print("> Ticket: Prioridad alta.")
else:
    print("> Ticket: Prioridad normal.")

