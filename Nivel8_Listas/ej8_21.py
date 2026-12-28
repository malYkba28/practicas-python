# Ejercicio 8.21 - Lenguaje favorito
# votos = []
#
# contar(votos, lenguaje)
#   regresa cuantas veces se voto por ese lenguaje (con return)
# sin_repetidos(votos)
#   regresa una lista NUEVA con cada lenguaje una sola vez (con return)
#
# Programa:
# while pide el lenguaje favorito hasta "fin" y lo agrega a votos
# Al final:
#   si no hay votos -> "No hay votos"
#   si hay -> muestra el total de votos,
#             la lista de lenguajes sin repetir,
#             y cada lenguaje con cuantos votos tiene
votos = []

def contar(votos, lenguaje):
    return votos.count(lenguaje)

def sin_repetidos(votos):
    sin_repetir = []
    for i in range(len(votos)):
        if votos[i] not in sin_repetir:
            sin_repetir.append(votos[i])
    return sin_repetir

lenguaje = input("Ingresa el lenguaje favorito: ").lower()
while(lenguaje != "fin"):
    votos.append(lenguaje)
    lenguaje = input("Ingresa el lenguaje favorito: ").lower()

if (len(votos) == 0):
    print("No hay votos")
else:
    print(f"Total de votos: {len(votos)}")
    lenguajex = sin_repetidos(votos)
    print(sin_repetidos(lenguajex))
    for i in range(len(lenguajex)):
        print(f"{lenguajex[i]} Votos: {contar(votos, lenguajex[i])}")