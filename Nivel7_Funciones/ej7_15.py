# Ejercicio 7.15 Boleta de calificaciones Crea dos funciones:
# promedio(c1, c2, c3): devuelve el promedio de tres calificaciones.
# resultado(prom): devuelve "Aprobado" si el promedio es 6 o más, y "Reprobado"
def promedio(c1, c2, c3):
    prom = (c1 + c2 + c3) / 3
    return prom

def resultado(prom):
    if(prom >= 6):
        return "Aprobado"
    else:
        return "Reprobado"

aprobados = 0
reprobados = 0 
alumnos = int(input("Ingresa cuantos alumnos hay: "))
for i in range(1, alumnos + 1):
    nombre = input(f"Ingresa el nombre del alumno {i}: ")
    cal1 = float(input("Ingresa la calificacion 1: "))
    cal2 = float(input("Ingresa la calificacion 2: "))
    cal3 = float(input("Ingresa la calificacion 3: "))
    prom = promedio(cal1, cal2, cal3)
    print(f"Nombre: {nombre}")
    print(f"Promedio: {prom}")
    print(f"Estado: {resultado(prom)} \n")
    if(resultado(prom) == "Aprobado"):
        aprobados += 1
    else:
        reprobados += 1

print(f"Aprobados: {aprobados}")
print(f"Reprobados: {reprobados}")