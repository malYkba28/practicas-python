# Ejercicio 6.2 Pide 5 calificaciones (usa for) e imprime el promedio, la más alta y la más baja
cal = float(input("Ingresa la calificacion: "))
suma = cal
mayor = cal
menor = cal
for i in range(1,5):
    cal = float(input("Ingresa la calificacion: "))
    suma = suma + cal
    if(cal > mayor):
        mayor = cal
    if(cal < menor):
        menor = cal
promedio = suma / 5
print(f"Promedio: {promedio}")
print(f"Mayor: {mayor}")
print(f"Menor: {menor}")