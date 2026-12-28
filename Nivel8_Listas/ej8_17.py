# Ejercicio 8.17 - Inventario de papeleria
#
# Crea estas funciones:
# mostrar_inventario(productos, cantidades) -> muestra cada producto con su cantidad
# actualizar(productos, cantidades, producto, nueva_cantidad) -> CAMBIA la
# cantidad de ese producto en la lista cantidades
# sin_existencia(productos, cantidades) -> regresa una LISTA con los productos
# que tienen cantidad 0
#
# En el programa:
# Muestra el inventario
# Con un while, pide el nombre del producto
# Si el usuario escribe "fin", el bucle termina
# Si el producto existe en la lista:
#   pide la nueva cantidad (int)
#   no puede ser negativa, si lo es muestra "Cantidad invalida"
#   y vuelve a pedirla hasta que sea valida
#   actualiza la cantidad
# Si el producto no existe, muestra "Producto no encontrado"
# Al terminar, muestra el inventario y la lista de productos sin existencia
productos = ["Lapiz", "Cuaderno", "Borrador", "Regla"]
cantidades = [10, 5, 0, 3]

def mostrar_inventario(productos, cantidades):
    for i in range(len(productos)):
        print(f"Producto: {productos[i]}, cantidad: {cantidades[i]} ")

def actualizar(productos, cantidades, producto, nueva_cantidad):
    posicion = productos.index(producto)# encuentra en que lugar quedo el producto
    cantidades[posicion] = nueva_cantidad# en cantidades en esa pocision actualiza con la nueva cantidad

def sin_existencia(productos, cantidades):
    no_hay = []
    for i in range(len(productos)):
        if cantidades[i] == 0:
            no_hay.append(productos[i])
    return no_hay

mostrar_inventario(productos, cantidades)
nombre_producto = input("Ingresa el nombre del producto: ")
while(nombre_producto != "fin"):
    if nombre_producto in productos:
        nueva_cantidad = int(input("Ingrese la nueva cantidad del producto: "))
        while (nueva_cantidad < 0):
            print("Cantidad invalida")
            nueva_cantidad = int(input("Ingrese la nueva cantidad del producto: "))
        actualizar(productos, cantidades, nombre_producto, nueva_cantidad)
    else:
        print("Producto no encontrado")
    nombre_producto = input("Ingresa el nombre del producto: ")

mostrar_inventario(productos, cantidades)
print(sin_existencia(productos, cantidades))