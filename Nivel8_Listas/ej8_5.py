# Ejercicio 8.5 Lista de pendientes
# Crea un programa con este menú que se repita hasta elegir 4:
# 1) Agregar pendiente
# 2) Ver pendientes
# 3) Eliminar pendiente
# 4) Salir
# Guarda los pendientes en una lista.
# Al ver los pendientes, muéstralos numerados. Si la lista está vacía, muestra "No hay pendientes".
# Al eliminar, pide el número del pendiente y quítalo de la lista.
# Si el número no existe, muestra "Número inválido".
# Usa una función por cada opción del menú.
print("---Bienvenido a la lista de pendientes---")
print("1) Agregar pendiente")
print("2) Ver pendientes")
print("3) Eliminar pendiente")
print("4) Salir")
opcion = int(input("Ingresa la opcion que desee: "))

lista = []# lista vacia

def agregar_pendiente(lista):
    agregar = input("Ingresa el pendiente: ")
    lista.append(agregar)

def ver_pendientes(lista):
    if len(lista) == 0:
        print("La lista esta vacia")
    else:
        numero = 1
        for pendiente in lista:
            print(f"{numero}. {pendiente}")
            numero += 1

def eliminar_pendiente(lista):
    ver_pendientes(lista)
    borrar = int(input("Ingresa el numero que desea borrar: "))
    if(borrar >= 1 and borrar <= len(lista)):
        lista.pop(borrar - 1)
    else:
        print("Numero invalido")

def menu(opcion):
    while opcion != 4:
        match opcion:
            case 1:
                agregar_pendiente(lista)
            case 2:
                ver_pendientes(lista)
            case 3:
                eliminar_pendiente(lista)
            case _:
                print("Opcion incorrecta")
        opcion = int(input("Ingrese otra accion: "))
    print("Usted decidio salir")
    print("Muchas gracias por su preferencia")

menu(opcion)