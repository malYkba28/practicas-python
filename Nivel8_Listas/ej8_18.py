# Ejercicio 8.18 - Agenda de contactos
#
# Crea estas funciones:
# mostrar_contactos(nombres, telefonos) -> muestra cada nombre con su telefono
# Si no hay contactos, muestra "No hay contactos"
# eliminar(nombres, telefonos, nombre) -> BORRA ese contacto de las dos listas
# (el nombre y su telefono)
#
# En el programa:
# Muestra los contactos
# Con un while, pide el nombre del contacto a eliminar
# Si el usuario escribe "fin", el bucle termina
# Si el contacto existe, eliminalo y muestra "Contacto eliminado"
# Si no existe, muestra "Contacto no encontrado"
# Al terminar, muestra los contactos que quedaron
# y cuantos contactos hay en total
nombres = ["Ana", "Luis", "Sofia", "Pedro"]
telefonos = ["3111234567", "3112223344", "3115556677", "3119998877"]

def mostrar_contactos(nombres, telefonos):
    if(len(nombres) == 0):
        print("No hay contactos")
    else:
        for i in range(len(nombres)):
            print(f"Nombre: {nombres[i]} Telefono: {telefonos[i]}")

def eliminar(nombres, telefonos, nombre):
    posicion = nombres.index(nombre)
    nombres.pop(posicion)
    telefonos.pop(posicion)    

mostrar_contactos(nombres, telefonos)

nombre = input("Ingresa el nombre: ")
while(nombre != "fin"):
    if nombre in nombres:
        eliminar(nombres, telefonos, nombre)
        print("Contacto eliminado")
    else: 
        print("Contacto no encontrado")
    nombre = input("Ingresa el nombre: ")

mostrar_contactos(nombres, telefonos)
print(f"Hay {len(nombres)} contactos")