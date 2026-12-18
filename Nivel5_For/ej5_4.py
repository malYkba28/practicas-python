# Ejercicio 5.4 Pide un número n e imprime la suma de 1 hasta n, ahora con for
num = int(input("Ingresa el numero: "))
suma = 0
for i in range(1,num + 1):# el num + 1 significa que tomara la siguiente posicion para que se agrege el numero
    suma = suma + i
print(f"Suma: {suma}")