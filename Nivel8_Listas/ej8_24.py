# Ejercicio 8.24 - Registro de asistencia
# alumnos = ["Ana", "Luis", "Sofia", "Pedro"]
# asistencia = []
#
# mostrar_reporte(alumnos, asistencia)
#   imprime cada alumno con cuantas veces asistio (sin return)
# nunca_vinieron(alumnos, asistencia)
#   regresa una lista con los alumnos que no asistieron nunca (con return)
#
# Programa:
# while pide el nombre del alumno que vino hasta "fin"
#   si esta en alumnos -> lo agrega a asistencia
#   si no -> "Alumno no registrado" (no lo agrega)
# Al final: muestra el reporte y la lista de los que nunca vinieron
alumnos = ["Ana", "Luis", "Sofia", "Pedro"]
asistencia = []

def mostrar_reporte(alumnos, asistencia):
    for i in range(len(alumnos)):
        print(f"{alumnos[i]} asistio: {asistencia.count(alumnos[i])}")

def nunca_vinieron(alumnos, asistencia):
    nunca = []
    for i in range(len(alumnos)):
        if alumnos[i] not in asistencia:
            nunca.append(alumnos[i])
    return nunca
            
nombre_alumno = input("Ingresa el nombre del alumno: ")
while(nombre_alumno != "fin"):
    if nombre_alumno in alumnos:
        asistencia.append(nombre_alumno)
    else:
        print("Alumno no registrado")
    nombre_alumno = input("Ingresa el nombre del alumno: ")

mostrar_reporte(alumnos,asistencia)
print(f"Nunca vinieron: {nunca_vinieron(alumnos, asistencia)}")