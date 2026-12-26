# Ejercicio 8.3 Funciones con listas
# Crea una función promedio(lista) que devuelva el promedio de los números de la lista.
# Crea una función mayor(lista) que devuelva el número más alto de la lista (sin usar max()).
# Crea una función menor(lista) que devuelva el número más bajo de la lista (sin usar min()).
# En el programa principal, crea una lista de números y usa las tres funciones para imprimir
# su promedio, el mayor y el menor.
# Pruébalas con al menos 3 listas de distinto tamaño.
def promedio(lista):
    suma = 0
    for numero in lista:
        suma += numero
    return suma / len(lista)

def mayor(lista):
    mas_alto = lista[0]
    for numero in lista:
        if numero > mas_alto:
            mas_alto = numero
    return mas_alto

def menor(lista):
    mas_bajo = lista[0]
    for numero in lista:
        if numero < mas_bajo:
            mas_bajo = numero
    return mas_bajo

lista1 = [8, 3, 10, 5]
lista2 = [-5, -2, -8]
lista3 = [7, 9, 6, 10, 8, 7]

print(f"Lista 1-> promedio: {promedio(lista1)}, mayor: {mayor(lista1)}, menor: {menor(lista1)}")
print(f"Lista 2-> promedio: {promedio(lista2)}, mayor: {mayor(lista2)}, menor: {menor(lista2)}")
print(f"Lista 3-> promedio: {promedio(lista3)}, mayor: {mayor(lista3)}, menor: {menor(lista3)}")