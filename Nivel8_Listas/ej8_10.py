# Ejercicio 8.10 Estadísticas rápidas
# Usando sum(), max(), min() y len():
# Crea una función promedio(lista) que devuelva el promedio.
# Crea una función rango(lista) que devuelva la diferencia entre el número mayor y el menor.
# Crea una función arriba_del_promedio(lista) que devuelva una NUEVA lista con los números
# que sean mayores que el promedio. Usa tu función promedio dentro de esta.
def promedio(lista):
    return sum(lista) / len(lista)

def rango(lista):
    mayor = max(lista)
    menor = min(lista)
    return mayor - menor

def arriba_del_promedio(lista):
    lista_promedio = [] 
    for elemento in lista:
        if elemento > promedio(lista):
            lista_promedio.append(elemento)
    return lista_promedio

temperaturas = [22, 25, 19, 30, 28, 18, 26]

print(promedio(temperaturas))              # 24.0
print(rango(temperaturas))                 # 12
print(arriba_del_promedio(temperaturas))   # [25, 30, 28, 26]
print(promedio([5, 5, 5]))                 # 5.0
print(arriba_del_promedio([5, 5, 5]))      # []