#Nombre: Algoritmo para comprobar si el número es positivo o negativo.
#Entrada: numero1
#Salidas: Depende del número que digite si es positivo o negativo.
#Proceso: Definir las variable numero1, escribir el mensaje para que la persona sepa si tiene que escribir un número, por último crear el "if" para definir si es positivo o negativo.
numero1 = float(input("Ingrese un número: "))
if numero1> 0:
    print("El número es positivo.")
elif numero1 == 0:
    print("El número es 0")
else:
    print("El número es negativo.")