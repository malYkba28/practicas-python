# Ejercicio 8.19 - Votacion
# candidatos = ["Ana", "Luis", "Sofia"]
# votos = [0, 0, 0]
#
# votar(candidatos, votos, candidato)
#   le suma 1 a los votos de ese candidato (sin return)
# mostrar_resultados(candidatos, votos)
#   imprime cada candidato con sus votos (sin return)
# ganador(candidatos, votos)
#   regresa el nombre del que tiene mas votos (con return)
#
# Programa:
# while pide candidato hasta "fin"
#   si existe -> votar / si no -> "Candidato no encontrado"
# Al final: muestra resultados
#   si la suma de votos es 0 -> "No hubo votos"
#   si no -> muestra el ganador
candidatos = ["Ana", "Luis", "Sofia"]
votos = [0, 0, 0]

def votar(candidatos, votos, candidato):
    posicion = candidatos.index(candidato)
    votos[posicion] = votos[posicion] + 1

def mostrar_resultados(candidatos, votos):
    for i in range(len(candidatos)):
        print(f"Candidato {candidatos[i]} obtuvo {votos[i]}")

def ganador(candidatos, votos):
    ganador = max(votos)    
    posicion = votos.index(ganador)
    return candidatos[posicion]

def mostrar_candidatos(candidatos):
    for i in range(len(candidatos)):
        print(f"Candidato: {candidatos[i]}")

mostrar_candidatos(candidatos)

candidato = input("Ingresa el candidato: ")
while(candidato != "fin"):
    if candidato in candidatos:
        votar(candidatos, votos, candidato)
    else: 
        print("Candidato no encontrado")
    candidato = input("Ingresa el candidato: ")

mostrar_resultados(candidatos, votos)
if sum(votos) == 0:
    print("No hubo votos")
else:
    print(f"Ganador: {ganador(candidatos, votos)}")