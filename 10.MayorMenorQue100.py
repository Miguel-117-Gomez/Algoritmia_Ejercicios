#Nombre: Algoritmo para comprobar si el número es mayor o menor que cien.
#Entrada: numero1
#Salidas: Depende del número puesto el sistema le dirá si es mayor o menor que cien.
#Proceso: Definir las variable de número1, escribir el mensaje para que la persona sepa que poner, crear el "if" para que el sistema sepa si el número es mayor o menor que cien.
numero1 = float(input("Digite un número: "))
if numero1 > 100:
    print("El número es mayor que 100.")
elif numero1 == 100:
    print("El número es 100.")
else:
    print("El número es menor que 100.")