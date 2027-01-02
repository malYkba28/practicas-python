# Ejercicio 9.1 - Mi primera clase
# Crea una clase Alumno
# __init__ recibe: nombre, edad y carrera, y los guarda con self
#
# Programa:
# crea dos alumnos:
#   alumno1 -> "Kevin", 20, "IA"
#   alumno2 -> "Diana", 19, "Software"
# muestra los datos de cada uno usando objeto.atributo
class Alumno:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

alumno_1 = Alumno("Kevin", 21, "IA")
alumno_2 = Alumno("Diana", 20, "Software")

print(f"Nombre: {alumno_1.nombre}, Edad: {alumno_1.edad}, Carrera: {alumno_1.carrera}")
print(f"Nombre: {alumno_2.nombre}, Edad: {alumno_2.edad}, Carrera: {alumno_2.carrera}")