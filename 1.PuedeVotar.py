#Nombre: Algoritmo para comprobar si la persona puede votar para la presidencia.
#Entrada: edad; nacionalidad
#Salidas: Depende de su edad y nacionalidad, el algoritmo le indica si puede votar o no.
#Proceso: Definir las variables de edad y nacionalidad, escribir lo que el sistema requiere, por último crear el "if" para que el sistema sepa si puede votar o no.
edad = int(input("Digite una edad: "))
nacionalidad = str(input("Escriba su nacionalidad: "))
if edad >= 18 or nacionalidad != "Colombiana":
    print("Usted puede votar.")
else:
    print("Usted no puede votar.")