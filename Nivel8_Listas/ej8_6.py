# Ejercicio 8.6 Lista de alumnos
# Crea una función agregar_alumno(lista, nombre) que agregue el nombre solo si NO está ya en la lista.
# Si ya existe, debe imprimir "Ese alumno ya está registrado".
# Crea una función buscar_alumno(lista, nombre) que devuelva True si el nombre está en la lista y False si no.
# Crea una función alumnos_ordenados(lista) que devuelva una NUEVA lista con los nombres en orden alfabético,
# sin cambiar la lista original.
def agregar_alumno(lista, nombre):
    if nombre in lista:
        print("Ese alumno ya esta registrado")
    else:
        lista.append(nombre)

def buscar_alumno(lista, nombre):
    if nombre in lista:
        return True
    else:
        return False

def alumnos_ordenados(lista):
    nueva_lista = sorted(lista)
    return nueva_lista

alumnos = []
agregar_alumno(alumnos, "Luis")
agregar_alumno(alumnos, "Ana")
agregar_alumno(alumnos, "Carlos")
agregar_alumno(alumnos, "Ana")           # Ese alumno ya está registrado

print(alumnos)                           # ['Luis', 'Ana', 'Carlos']
print(buscar_alumno(alumnos, "Carlos"))  # True
print(buscar_alumno(alumnos, "Pedro"))   # False
print(alumnos_ordenados(alumnos))        # ['Ana', 'Carlos', 'Luis']
print(alumnos)                           # ['Luis', 'Ana', 'Carlos']