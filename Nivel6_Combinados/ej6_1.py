# Ejercicio 6.1 Pares e impares Pide un número n y cuenta cuántos números pares y cuántos impares hay del 1 al n.
num = int(input("Ingresa el numero: "))
par = 0
impar = 0
for i in range(1,num + 1):
    if((i % 2) == 0 ):
        par = par + 1
    else:
        impar = impar + 1
print(f"Numero: {num}")
print(f"Pares: {par}")
print(f"Impares: {impar}")