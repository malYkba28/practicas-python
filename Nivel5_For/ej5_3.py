# Ejercicio 5.3 Pide un número e imprime su tabla de multiplicar del 1 al 10.
num = int(input("Ingrese el numero: "))
for i in range(1,11):
    print(f"{num} x {i} = {i * num}")