# Ejercicio 6.5 Triángulo, pide un número n e imprime un triángulo de asteriscos con n filas.
numero_filas = int(input("Ingresa el numero de filas: "))
for i in range(1, numero_filas + 1):
    print("*" * i)