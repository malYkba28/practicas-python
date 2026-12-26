# Ejercicio 8.2 Calificaciones en una lista
# Crea una lista vacía llamada calificaciones.
# Con un for, pide 5 calificaciones al usuario y agrégalas a la lista con .append().
# Imprime la lista completa.
# Recorriendo la lista con un for, calcula la suma, la calificación más alta y la más baja
# Imprime el promedio, la más alta y la más baja.
calificaciones = [] #lista vacia

for i in range(1,5 + 1):
    calificacion = float(input(f"Ingresa la calificacion {i}: "))
    calificaciones.append(calificacion)

suma = 0
mayor = calificaciones[0]
menor = calificaciones[0]

for cal in calificaciones:
    suma += cal
    if cal > mayor:
        mayor = cal
    if cal < menor:
        menor = cal
   
print(calificaciones)
print(f"Mayor: {mayor}")
print(f"Menor: {menor}")
print(f"Promedio: {suma / i}")