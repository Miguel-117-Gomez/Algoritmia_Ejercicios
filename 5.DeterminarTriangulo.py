#Nombre: Algoritmo para comprobar el tipo de triángulo.
#Entrada: lado1; lado2; lado3
#Salidas: Depende de los lados del triángulo el sistema le dirá el tipo de triángulo.
#Proceso: Definir las variables de cada lado del triángulo, escribir el texto para que la persona sepa qué lado del triángulo poner, poner "if" para que dependiendo de el lado que ponga el sistema diga el tipo del triángulo.
lado1 = int(input("Ingrese el primer lado del triángulo: "))
lado2 = int(input("Ingrese el segundo lado del triángulo: "))
lado3 = int(input("Ingrese el tercer lado del triángulo: "))
if lado1 == lado2 == lado3:
    print("El triángulo es equilatero.")
elif (lado1 == lado2 or lado2 == lado3 or lado3 == lado1):
    print("El triángulo es isosceles.")
else: 
    print("El triángulo es escaleno.")