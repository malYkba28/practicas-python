# Ejercicio 8.8 Pedazos de una lista
# Crea una función primeros(lista, n) que devuelva una NUEVA lista con los primeros n elementos.
# Crea una función ultimos(lista, n) que devuelva una NUEVA lista con los últimos n elementos.
# Usa rebanadas (slices) en las dos.
def primeros(lista, n):
    return lista[0: n]

def ultimos(lista, n):
    return lista[len(lista) - n : ]

dias = ["lun", "mar", "mie", "jue", "vie", "sab", "dom"]

print(primeros(dias, 3))   # ['lun', 'mar', 'mie']
print(primeros(dias, 1))   # ['lun']
print(ultimos(dias, 2))    # ['sab', 'dom']
print(ultimos(dias, 5))    # ['mie', 'jue', 'vie', 'sab', 'dom']
print(dias)                # ['lun', 'mar', 'mie', 'jue', 'vie', 'sab', 'dom'] 