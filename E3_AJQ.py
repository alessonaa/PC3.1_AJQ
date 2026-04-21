# ------------------------------------------------
#      A L E S S A N D R A      J U A R E Z
# ------------------------------------------------

# e j e r c i c i o    T r e s
# Solicitamos datos
print("-- Descuentos en supermercado --")
print(" ")
monto = int(input(">. Ingrese el monto de su compra: "))
# Condicion
if monto > 500:
    print("¡ Has ganado un 20% de decuento !")
    descuento = monto * 0.20
elif monto >= 300:
    print("¡ Has ganado un 15% de decuento !")
    descuento = monto * 0.15
elif monto >= 100:
    print("¡ Has ganado un 10% de decuento !")
    descuento = monto * 0.10
else:
    print("Lo siento, no hay descuento :c")
# TOTAL
total = monto - descuento
# factura
print(" ")
print(">. Total sin descuento: ", monto)
print(">. Descuento asignado: ", descuento)
print(">. Total a pagar con descuento incluido: ", total)