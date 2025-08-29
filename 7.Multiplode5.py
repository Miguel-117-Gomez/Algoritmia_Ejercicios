#Nombre: Algoritmo para comprobar si el número es múltiplo de cinco o no.
#Entrada: numero
#Salidas: Depende del número que haya puesto el sistema le dirá si es múltiplo de 5 o no.
#Proceso: Definir las variables de numero, crear el mensaje para que la persona sepa que escribir, crear el "if" donde se pondrá que cada que el número termine en 5 o en 0 sea múltiplo de cinco.
numero = int(input("Ingrese un número: "))
if (numero % 5 == 0 ):
    print("El número es multiplo de 5.")
else:
    print("El número no es multiplo de 5.")