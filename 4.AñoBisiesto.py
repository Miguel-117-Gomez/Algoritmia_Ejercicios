#Nombre: Algoritmo para comprobar si el año es bisiesto o no.
#Entrada: year
#Salidas: Depende del año que ponga el sistema le dirá si el año es bisiesto o no.
#Proceso: Crear la variable year, poner el mensaje para que la persona sepa que tiene que poner un año, crear el "if" donde haremos una división para decirle al sistema que cada 4 años el año es bisiesto y que cuando termine el año en un dígito como 100 o 400 no sea bisiesto.
year = int(input("ingrese un año: "))
if (year % 4 == 0 and year % 100 != 0 ) or (year % 400 == 0):
    print("El año es bisiesto.")
else:
    print("El año no es bisiesto.")