# Ejercicio 8.7 Duplicar números
# Crea una función duplicar(lista) que devuelva una NUEVA lista
# con cada número de la lista multiplicado por 2.
# La lista original no debe cambiar.
def duplicar(lista):
    nueva_lista = []
    for numero in lista:
        doble = numero * 2
        nueva_lista.append(doble)
    return nueva_lista

numeros = [1, 5, 3, 10]

print(duplicar(numeros))     # [2, 10, 6, 20]
print(duplicar([]))          # []
print(duplicar([7]))         # [14]
print(numeros)               # [1, 5, 3, 10]