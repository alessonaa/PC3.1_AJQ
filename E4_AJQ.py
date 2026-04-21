# ------------------------------------------------
#      A L E S S A N D R A      J U A R E Z
# ------------------------------------------------

# e j e r c i c i o    C u a t r o
print("-- Validacion de acceso a parque de diversiones --")
print(" ")
estatura = float(input(">. Ingrese su estatura: "))
acompaniante = True

#Condicion
if estatura >= 1.30:
    print(" ¡ Acceso aceptado !")
else:
    if estatura >= 1.20 and acompaniante:
        print(" Puedes ingresar con tu acompañante. ")
    else:
        print(" ¡ Acceso denegado !")