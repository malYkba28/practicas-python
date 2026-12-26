# Ejercicio 8.4 Filtrar listas
# Crea una función pares(lista) que devuelva una NUEVA lista solo con los números pares.
# Crea una función mayores_que(lista, limite) que devuelva una NUEVA lista con los números
# mayores que el límite.
# Crea una función contar(lista, valor) que devuelva cuántas veces aparece valor en la lista.
# La lista original no debe cambiar.
def pares(lista):
    lista_pares = []# lista vacia
    for numero in lista:
        if ((numero % 2)== 0):# revisa que el numero sea par
            lista_pares.append(numero)
    return lista_pares

def mayores_que(lista, limite):
    lista_mayores = []
    for numero in lista:
        if (numero > limite):
            lista_mayores.append(numero)
    return lista_mayores

def contar(lista, valor):
    contador = 0 
    for numero in lista:
        if (numero == valor):
            contador += 1
    return contador

numeros = [4, 7, 10, 3, 8, 7, 1, 7]

print(pares(numeros))              
print(mayores_que(numeros, 5))     
print(contar(numeros, 7))         
print(contar(numeros, 2))         
print(numeros)                    