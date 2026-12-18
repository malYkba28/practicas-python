# Ejercicio 4.3 Pide un número e imprime la suma de todos los números desde 1 hasta n.
num = int(input("Ingresa el numero: "))
contador = 1
suma = 0 
while(contador <= num):
    suma = suma + contador
    contador = contador + 1
print(f"Suma: {suma}")