# Ejercicio 9.2 - Metodos
# Usa la clase Alumno del 9.1 y agregale:
#
# presentarse(self)
#   imprime: "Hola, soy <nombre>, tengo <edad> anios y estudio <carrera>" (sin return)
# es_mayor_de_edad(self)
#   regresa True si la edad es 18 o mas, si no False (con return)
#
# Programa:
# crea tres alumnos:
#   "Kevin", 21, "IA" / "Diana", 20, "Software" / "Luis", 16, "Redes"
# llama presentarse de cada uno
# muestra si cada uno es mayor de edad
class Alumno:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    def presentarse(self):
        print(f"Hola, soy {self.nombre}, tengo {self.edad} y estudio la carrera de {self.carrera}")

    def es_mayor_de_edad(self):
        return self.edad >= 18

alumno_1 = Alumno("Kevin", 21, "IA")
alumno_2 = Alumno("Diana", 20, "Software")
alumno_3 = Alumno("Luis", 16, "Redes")


alumno_1.presentarse()
print(f"{alumno_1.nombre} es mayor de edad: {alumno_1.es_mayor_de_edad()}")
alumno_2.presentarse()
print(f"{alumno_2.nombre} es mayor de edad: {alumno_2.es_mayor_de_edad()}")
alumno_3.presentarse()
print(f"{alumno_3.nombre} es mayor de edad: {alumno_3.es_mayor_de_edad()}")