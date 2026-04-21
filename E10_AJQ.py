# ------------------------------------------------
#      A L E S S A N D R A      J U A R E Z
# ------------------------------------------------

# e j e r c i c i o    D i e z
print(" -- Validacion de elegibilidad -- ")
print(" ")
nombre = input(">. Ingrese su nombre: ")
cantProyect = int(input(">. Proyectos completados durante el año: "))
cursos = int(input(">. Cantidad de cursos completados: "))
reconocimiento = input(" >. He recibido un reconocimiento (si/no): ")

if cantProyect >= 5 and cursos >= 3 and reconocimiento == "si":
    print(nombre, ", ¡ Excelente ! ")
    print("Has ganado el bono máximo")
elif cantProyect >=3 and cursos >= 2:
    print(nombre, ", ¡ Felicidades ! ")
    print("Has ganado el bono estándar")
elif cantProyect >= 1:
    print(nombre, ", ¡ Que bien ! ")
    print("Has ganado el bono de participacion")
else:
    print(nombre, ", ¡ Sigue intentando ! ")
    print("No obtendras un bono este año")