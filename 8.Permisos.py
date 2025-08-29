#Nombre: Algoritmo para comprobar si tiene acceso o no.
#Entrada: rol1
#Salidas: Depende de si es Admin o Usuario el sistema le dirá si tiene acceso.
#Proceso: Definir las variables de rol1 como texto, poner el mensaje para que la persona sepa que poner, crear el "if" para que el sistema le diga a la persona si tiene acceso o no.
rol1 = str(input("Ingrese su rol (Admin/Usuario): "))
if rol1 == "Admin":
    print("Acceso concedido.")
else:
    print("Acceso denegado.")