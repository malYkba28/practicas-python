# Ejercicio 8.22 - Pedidos de la cafeteria
# pedidos = []
#
# contar(pedidos, producto)
#   regresa cuantas veces se pidio ese producto (con return)
# sin_repetidos(pedidos)
#   regresa una lista NUEVA con cada producto una sola vez (con return)
# mas_de_una_vez(pedidos)
#   regresa una lista con los productos que se pidieron 2 veces o mas (con return)
#   usa sin_repetidos y contar adentro
#
# Programa:
# while pide el producto hasta "fin" y lo agrega a pedidos
# Al final:
#   si no hay pedidos -> "No hay pedidos"
#   si hay -> muestra el total de pedidos,
#             la lista sin repetir,
#             cada producto con cuantas veces se pidio,
#             y la lista de los que se pidieron mas de una vez
pedidos = []

def contar(pedidos, producto):
    return pedidos.count(producto)

def sin_repetidos(pedidos):
    sin_repetir = []
    for i in range(len(pedidos)):
        if pedidos[i] not in sin_repetir:
            sin_repetir.append(pedidos[i])
    return sin_repetir

def mas_de_una_vez(pedidos):
    mas_veces = []
    no_repetidos = sin_repetidos(pedidos)
    for i in range(len(no_repetidos)):
        if (contar(pedidos, no_repetidos[i]) >= 2):
            mas_veces.append(no_repetidos[i])
    return mas_veces

producto = input("Ingresa el producto: ").lower()
while(producto != "fin"):
    pedidos.append(producto)
    producto = input("Ingresa el producto: ").lower()

if (len(pedidos) == 0):
    print("No hay pedidos")
else:
    print(f"Total de pedidos: {len(pedidos)}")
    print(f"Lista sin repetir: {sin_repetidos(pedidos)}")
    no_repetidos = sin_repetidos(pedidos)
    for i in range(len(no_repetidos)):
        print(f"{no_repetidos[i]}: {contar(pedidos, no_repetidos[i])}")
    print(f"Mas de una vez {mas_de_una_vez(pedidos)}")