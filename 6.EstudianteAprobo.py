#Nombre: Algoritmo para comprobar si el estudiantes pasó el examen o no.
#Entrada: nota
#Salidas: Depende de la nota el algoritmo le dirá si aprobó o no el examen.
#Proceso: Definir la variable nota, poner el mensaje para que la persona sepa que tiene que poner, crear el "if" para que el sistema sepa si el aprendiz aprobó o no.
nota = int(input("ingrese la nota del estudiante del 1 al 100: "))
if (nota >= 60):
    print("El estudiante aprobó.")
else:
    print("El estudiante reprobó.")