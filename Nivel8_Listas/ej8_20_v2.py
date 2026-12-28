# Ejercicio 8.20 v2 - Ventas de frutas
# ventas = []
#
# contar(ventas, fruta)
#   regresa cuantas veces se vendio esa fruta (con return)
# sin_repetidos(ventas)
#   regresa una lista NUEVA con cada fruta una sola vez (con return)
#
# Programa:
# while pide la fruta vendida hasta "fin" y la agrega a ventas
# Al final:
#   si no hay ventas -> "No hubo ventas"
#   si hay -> muestra el total de ventas,
#             la lista de frutas sin repetir,
#             y cada fruta con cuantas veces se vendio
ventas = []

def contar(ventas, fruta):
    return ventas.count(fruta)

def sin_repetidos(ventas):
    sin_repetir = []
    for i in range(len(ventas)):
        if ventas[i] not in sin_repetir:
            sin_repetir.append(ventas[i])
    return sin_repetir

fruta = input("Ingresa la fruta vendida: ").lower()
while(fruta != "fin"):
    ventas.append(fruta)
    fruta = input("Ingresa la fruta vendida: ").lower()

if (len(ventas) == 0):
    print("No hubo ventas") 
else:
    print(f"Total de ventas: {len(ventas)}") 
    print(sin_repetidos(ventas))  
    frutas = sin_repetidos(ventas)
    for i in range(len(frutas)):
        print(f"{frutas[i]}: {contar(ventas, frutas[i])}")