# Ejercicio 8.15 - Registro de calificaciones
# Crea dos listas vacias: materias y calificaciones
# Con un while, pide el nombre de la materia
# Si el usuario escribe "fin", el bucle termina
# Si no, pide la calificacion (int)
# La calificacion debe estar entre 0 y 100
# Si no lo esta, muestra "Calificacion invalida" y vuelve a pedirla
# hasta que sea valida
# Cuando sea valida, agrega la materia y la calificacion a sus listas
#
# Crea estas funciones:
# aprobadas(calificaciones) -> regresa CUANTAS calificaciones son de 70 o mas
# reprobadas(materias, calificaciones) -> regresa una LISTA con las materias
# que tienen menos de 70
# peor_materia(materias, calificaciones) -> regresa la materia con la
# calificacion mas baja
#
# Al terminar de registrar:
# Si no hay materias, muestra "No registraste materias"
# Si hay, muestra cuantas aprobo, la lista de reprobadas y la peor materia
materias = []
calificaciones = []

usuario_materias = input("Ingresa el nombre de la materia: ").lower()
while(usuario_materias != "fin"):
    usuario_calificaciones = int(input("Ingresa la calificacion de esa materia: "))
    while(usuario_calificaciones < 0 or usuario_calificaciones > 100):
        print("Calificacion invalida")
        usuario_calificaciones = int(input("Ingresa la calificacion de esa materia: "))
    materias.append(usuario_materias)
    calificaciones.append(usuario_calificaciones)
    usuario_materias = input("Ingresa el nombre de la materia: ").lower()

def aprobadas(calificaciones):
    aprobadas = 0 
    for i in range(len(calificaciones)):
        if (calificaciones[i] >= 70 and calificaciones[i] <= 100):
            aprobadas += 1
    return aprobadas

def reprobadas(materias, calificaciones):
    reprobadas = []
    for i in range(len(calificaciones)):
        if (calificaciones[i] < 70):
            reprobadas.append(materias[i])
    return reprobadas

def peor_materia(materias, calificaciones):
    peor_materia = min(calificaciones)
    posicion = calificaciones.index(peor_materia)
    return materias[posicion]

if (len(calificaciones) == 0):
    print("No registraste materias")
else:
    print(f"Aprobaste {aprobadas(calificaciones)} materias")
    print(f"Reprobadas: {reprobadas(materias, calificaciones)}")
    print(f"Peor materia: {peor_materia(materias, calificaciones)}")