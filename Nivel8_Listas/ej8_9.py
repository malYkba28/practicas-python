# Ejercicio 8.9 Más rebanadas
# Crea una función sin_extremos(lista) que devuelva una NUEVA lista sin el primer
# ni el último elemento.
# Crea una función primera_mitad(lista) que devuelva una NUEVA lista con la primera
# mitad de los elementos. Si la cantidad es impar, el elemento de en medio no se incluye.
# Usa rebanadas en las dos.
def sin_extremos(lista):
    return lista[1 : len(lista) - 1]

def primera_mitad(lista):
    if len(lista) % 2 == 0:
        return lista[0: len(lista) // 2]
    else:
        return lista[0: (len(lista) -1) // 2]

numeros = [10, 20, 30, 40, 50, 60]
letras = ["a", "b", "c", "d", "e"]

print(sin_extremos(numeros))     # [20, 30, 40, 50]
print(sin_extremos(letras))      # ['b', 'c', 'd']
print(primera_mitad(numeros))    # [10, 20, 30]
print(primera_mitad(letras))     # ['a', 'b']
print(numeros)                   # [10, 20, 30, 40, 50, 60]