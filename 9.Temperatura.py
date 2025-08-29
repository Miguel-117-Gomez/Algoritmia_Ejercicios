#Nombre: Algoritmo para comprobar si la temperatura es suficiente para congelar o no.
#Entrada: temperatura
#Salidas: Depende de la temperatura puesta el sistema le dirá si es suficiente para congelar o no.
#Proceso: Definir las variables de temperatura, escribir el mensaje para que la persona sepa que tiene que escribir, crear el "if" para saber si la temperatura escrita es suficiente para congelar o no.
temperatura = float(input("Ingrese la temperatura: "))
if temperatura>= 1:
    print("La temperatura no es suficiente para congelar.")
else:
    print("La temperatura es suficiente para congelar.")