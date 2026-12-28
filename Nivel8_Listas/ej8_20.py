# Ejercicio 8.20 - Encuesta de colores
# respuestas = []
#
# contar(respuestas, color)
#   regresa cuantas veces aparece ese color en la lista (con return)
# sin_repetidos(respuestas)
#   regresa una lista NUEVA con cada color una sola vez (con return)
#   Ejemplo: ["rojo", "azul", "rojo"] -> ["rojo", "azul"]
#
# Programa:
# while pide un color hasta "fin" y lo agrega a respuestas
# Al final:
#   si no hay respuestas -> "No hay respuestas"
#   si hay -> muestra el total de respuestas,
#             la lista sin repetidos,
#             y cada color con cuantas veces aparece
respuestas = []

def contar(respuestas, color):
    return respuestas.count(color)

def sin_repetidos(respuestas):
    sin_repetir = []
    for i in range(len(respuestas)):
        if respuestas[i] not in sin_repetir:
            sin_repetir.append(respuestas[i])
    return sin_repetir

color = input("Ingresa el color: ").lower()
while(color != "fin"):
    respuestas.append(color)
    color = input("Ingresa el color: ").lower()

if (len(respuestas) == 0):
    print("No hay respuestas")
else:
    print(f"Total de respuestas: {len(respuestas)}")
    colores = sin_repetidos(respuestas)
    print(f"Colores: {colores}")
    for i in range(len(colores)):
        print(f"{colores[i]}: {contar(respuestas, colores[i])}")