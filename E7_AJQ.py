# ------------------------------------------------
#      A L E S S A N D R A      J U A R E Z
# ------------------------------------------------

# e j e r c i c i o    S i e t e
print(" -- Sistema de asignacion --")
print(" ")
# Pedir los años de experiencia
experiencia = int(input(">. Ingrese sus años de experiencia: "))
# Preguntar qué tipo de tecnología prefiere trabajar
opc = input("Elige tu opcion para trabajar (backend/frontend/fullstack): ")
# Según la experiencia (senior o junior)
if experiencia >= 5:
    senior = True
else:
    senior = False
# asignar un proyecto adecuado
if opc == "backend" and senior:
    print("Microservicios para banca digital")
elif opc == "frontend" and senior:
    print("Plataforma de ventas en tiempo real. ")
elif opc == "fullstack" and senior:
    print("Sistema ERP completo")
elif opc == "backend" and not senior:
    print("APIs básicas para e-commerce.")
elif opc == "frontend" and not senior:
    print("Diseño de landing pages. ")
elif opc == "fullstack" and not senior:
    print("Módulo de autenticación de usuarios. ")

