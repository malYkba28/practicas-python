# Ejercicio 8.26 - Caja de la tienda
# productos = ["Pan", "Leche", "Huevo"]
# precios = [10, 25, 40]
# ventas = []
#
# conteos(productos, ventas)
#   regresa una lista con cuantas veces se vendio cada producto (con return)
#   Ejemplo: ventas = ["Pan", "Pan", "Huevo"] -> [2, 0, 1]
#
# ingresos(productos, precios, ventas)
#   regresa una lista con el dinero que dejo cada producto (con return)
#   dinero = cuantas veces se vendio * su precio
#   usa conteos adentro
#   Ejemplo: con las ventas de arriba -> [20, 0, 40]
#
# mas_dinero(productos, precios, ventas)
#   regresa el nombre del producto que dejo mas dinero (con return)
#   usa ingresos adentro
#
# Programa:
# while pide el producto vendido hasta "fin"
#   si existe -> lo agrega a ventas / si no -> "Producto no existe"
# Al final:
#   si no hubo ventas -> "No hubo ventas"
#   si hubo -> muestra cada producto con sus ventas y su dinero,
#             el total de dinero y el producto que dejo mas dinero
productos = ["Pan", "Leche", "Huevo"]
precios = [10, 25, 40]
ventas = []

def conteos(productos, ventas):
    cantidad = []
    for i in range(len(productos)):
        cantidad.append(ventas.count(productos[i]))
    return cantidad

def ingresos(productos, precios, ventas):
    cantidades = conteos(productos, ventas)
    dinero = []
    for i in range(len(productos)):
        dinero.append(precios[i] * cantidades[i])
    return dinero 

def mas_dinero(productos, precios, ventas):
    dinero = ingresos(productos, precios, ventas)
    max_dinero = max(dinero)
    posicion = dinero.index(max_dinero)
    return productos[posicion]

producto = input("Ingresa el producto: ")
while(producto != "fin"):
    if producto in productos:
        ventas.append(producto)
    else:
        print("Producto no existe")
    producto = input("Ingresa el producto: ")

if(len(ventas) == 0):
    print("No hubo ventas")
else: 
    contar = conteos(productos, ventas)
    pago = ingresos(productos, precios, ventas)
    for i in range(len(productos)):
        print(f"Producto: {productos[i]} Cantidad: {contar[i]} Genero: ${pago[i]}")
    print(f"Total de dinero: ${sum(pago)}")
    print(f"Producto que vendio mas: {mas_dinero(productos, precios, ventas)}")