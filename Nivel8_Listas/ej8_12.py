# Ejercicio 8.12 Boleta con listas paralelas
# Crea una función mostrar_boleta(nombres, calificaciones) que imprima cada alumno
# con su calificación, uno por línea.
# Crea una función mejor_alumno(nombres, calificaciones) que devuelva el NOMBRE del alumno
# con la calificación más alta.
# Crea una función reprobados(nombres, calificaciones) que devuelva una NUEVA lista con los
# nombres de los alumnos con calificación menor a 6.
nombres = ["Kevin", "Yahir", "Rocky", "Diana", "Jesus"]
calificaciones = [10, 5, 8, 4, 6]

def mostrar_boleta(nombres, calificaciones):
    for i in range(len(nombres)):
        print(f"{nombres[i]} tiene {calificaciones[i]} de calificacion")

def mejor_alumno(nombres, calificaciones):
    mejor = max(calificaciones)
    posicion = calificaciones.index(mejor)
    return nombres[posicion]

def reprobados(nombres, calificaciones):
    lista_reprobados = []
    for i in range(len(calificaciones)):
        if calificaciones[i] < 6:
            lista_reprobados.append(nombres[i])
    return lista_reprobados
            

mostrar_boleta(nombres, calificaciones)
print(reprobados(nombres, calificaciones))
print(mejor_alumno(nombres, calificaciones))                    # Kevin
print(mejor_alumno(["Ana", "Luis", "Carla"], [7, 9, 6]))        # Luis  