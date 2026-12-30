# Ejercicio 8.23 - Asistencia
# alumnos = ["Ana", "Luis", "Sofia", "Pedro"]
# asistencia = ["Ana", "Luis", "Ana", "Sofia", "Ana", "Luis"]
# (asistencia tiene un nombre por cada dia que el alumno vino)
#
# Parte A: con un for, muestra cada alumno con cuantas veces asistio
# Parte B: con otro for, muestra solo los alumnos que nunca vinieron (0)
#
# Usa .count() directo, sin crear funciones
alumnos = ["Ana", "Luis", "Sofia", "Pedro"]
#asistencia = ["Ana", "Luis", "Ana", "Sofia", "Ana", "Luis"]
asistencia = ["Pedro", "Pedro", "Sofia"]

for i in range(len(alumnos)):
    print(f"{alumnos[i]} {asistencia.count(alumnos[i])}")

for i in range(len(alumnos)):
    if alumnos[i] not in asistencia:
        print(f"Nunca vino: {alumnos[i]}")