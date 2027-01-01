# Ejercicio 8.27 - Calificaciones del grupo
# alumnos = ["Ana", "Luis", "Sofia", "Pedro"]
# calificaciones = []
#
# promedio(calificaciones)
#   regresa el promedio de la lista (con return)
# aprobados(alumnos, calificaciones)
#   regresa una lista con los alumnos que sacaron 70 o mas (con return)
# mejor(alumnos, calificaciones)
#   regresa el nombre del que saco la calificacion mas alta (con return)
# arriba_del_promedio(alumnos, calificaciones)
#   regresa una lista con los alumnos que sacaron MAS que el promedio (con return)
#   usa promedio adentro
#
# Programa:
# con un for que recorra alumnos, pide la calificacion de cada uno (int)
#   debe estar entre 0 y 100, si no -> "Calificacion invalida" y la vuelve a pedir
#   la agrega a calificaciones
# Al final muestra: el promedio, los aprobados, el mejor y los de arriba del promedio
alumnos = ["Ana", "Luis", "Sofia", "Pedro"]
calificaciones = []

def promedio(calificaciones):
    suma = 0
    for i in range(len(calificaciones)):
        suma += calificaciones[i]
    prom = suma / len(calificaciones)
    return prom

def aprobados(alumnos, calificaciones):
    pasaron = []
    for i in range(len(alumnos)):
        if calificaciones[i] >= 70:
            pasaron.append(alumnos[i])
    return pasaron

def mejor(alumnos, calificaciones):
    best = max(calificaciones)
    posision = calificaciones.index(best)# lista.index(lo que buscamos)
    return alumnos[posision]

def arriba_del_promedio(alumnos, calificaciones):
    promedio_alto = []
    prom = promedio(calificaciones)
    for i in range(len(calificaciones)):
        if calificaciones[i] > prom:
            promedio_alto.append(alumnos[i])
    return promedio_alto

for i in range(len(alumnos)):
    calificacion = int(input(f"Ingresa la calificacion de {alumnos[i]}: "))
    while(calificacion < 0 or calificacion > 100):
        print("Calificacion invalida")
        calificacion = int(input(f"Ingresa la calificacion de {alumnos[i]}: ")) 
    calificaciones.append(calificacion)

print(f"Promedio: {promedio(calificaciones)}")
print(f"Alumnos aprobados: {aprobados(alumnos, calificaciones)}")
print(f"Alumno con mejor calificacion: {mejor(alumnos, calificaciones)}")
print(f"Alumnos con calificacion arriba del promedio: {arriba_del_promedio(alumnos, calificaciones)}")