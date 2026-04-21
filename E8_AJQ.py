# ------------------------------------------------
#      A L E S S A N D R A      J U A R E Z
# ------------------------------------------------

# e j e r c i c i o    O c h o
print(" -- Evaluador de contraseñas -- ")
# Solicitar contraseña
passw = input(">. Introduce una contraseña: ")
# Longitud de la contraseña
longitud = len(passw)
#Verificamos si contiene números
numeros = any(char.isdigit() for char in passw)
# Verificamos si contiene mayúsculas
mayusculas = any(char.isupper() for char in passw)
#Seguridad de la contraseña
if longitud >= 12 and numeros and mayusculas:
    print("¡ Contraseña fuerte !")
elif longitud >= 8 and (numeros or mayusculas) :
    print("Contraseña intermedia. Recomendar mejorarla.")
else:
    print("¡ CONTRASEÑA DEBIL !")
    print(" Es necesario un cambio de contraseña ")
