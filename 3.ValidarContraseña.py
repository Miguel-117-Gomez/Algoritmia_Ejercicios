#Nombre: Algoritmo para comprobar si la contraseña es correcta o no.
#Entrada: contraseña1
#Salidas: Depende de la contraseña que ponga el sistema le dará acceso o no.
#Proceso: Definir la variable contraseña1, escribir el mensaje para que la persona entienda que hay que poner la contraseña, por último crear "if" para que el sistema reconozca si la contraseña es la correcta o no.
contraseña1 = str(input("Ingrese su contraseña: "))
if contraseña1 == "pasword":
    print("Contraseña correcta.")
else:
    print("Contraseña incorrecta.")