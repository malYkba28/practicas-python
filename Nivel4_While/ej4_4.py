# Ejercicio 4.4 Pide números una y otra vez hasta que el usuario escriba 0.
# Al final, imprime cuántos números escribió (sin contar el 0) y cuánto suman.
suma = 0
cantidad_numeros = 0
num = int(input("Ingresa el numero: "))
while (num != 0):
    suma = suma + num
    cantidad_numeros = cantidad_numeros + 1
    num = int(input("Ingresa el numero: "))
print(f"Cantidad de numeros contados: {cantidad_numeros}")
print(f"Suma: {suma}")