# Ejercicio 8.25 - Goles del torneo
# jugadores = ["Luis", "Marco", "Diego", "Raul"]
# goles = []
#
# conteos(jugadores, goles)
#   regresa una lista NUEVA con los goles de cada jugador, en el mismo orden (con return)
#   Ejemplo: goles = ["Marco", "Luis", "Marco"] -> [1, 2, 0, 0]
# goleador(jugadores, goles)
#   regresa el nombre del que metio mas goles (con return)
#   usa conteos adentro
#
# Programa:
# while pide quien metio gol hasta "fin"
#   si esta en jugadores -> lo agrega a goles
#   si no -> "Jugador no registrado"
# Al final:
#   si no hubo goles -> "No hubo goles"
#   si hubo -> muestra cada jugador con sus goles, el total y el goleador
jugadores = ["Luis", "Marco", "Diego", "Raul"]
goles = []

def conteos(jugadores, goles):
    lista_goles = []
    for i in range(len(jugadores)):
        lista_goles.append(goles.count(jugadores[i]))
    return lista_goles

def goleador(jugadores, goles):
    cantidad = conteos(jugadores, goles)
    goleador = max(cantidad)
    posicion = cantidad.index(goleador)
    return jugadores[posicion]

anotador = input("Quien anoto: ")
while(anotador != "fin"):
    if anotador in jugadores:
        goles.append(anotador)
    else:
        print("El jugador no esta registrado")
    anotador = input("Quien anoto: ")

if(len(goles) == 0):
    print("No hubo goles")
else:
    cantidad = conteos(jugadores, goles)          
    for i in range(len(jugadores)):
        print(f"{jugadores[i]} anoto {cantidad[i]} goles")
    print(f"Total de goles: {len(goles)}")
    print(f"Goleador: {goleador(jugadores, goles)}")