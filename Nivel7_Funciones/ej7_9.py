# Ejercicio 7.9 Calificación con letra
#Crea una función letra_calificacion(nota) que devuelva una letra según la calificación (de 0 a 100):
#90 a 100 → "A"
#80 a menos de 90 → "B"
#70 a menos de 80 → "C"
#60 a menos de 70 → "D"
#menos de 60 → "F"
#menor que 0 o mayor que 100 → "Inválida"
def letra_calificacion(nota):
    if(nota >= 0 and nota <= 100):
        if(nota >= 90 and nota <= 100):
            return "A"
        elif(nota >= 80 and nota < 90):
            return "B"
        elif(nota >= 70 and nota < 80):
            return "C"
        elif(nota >= 60 and nota < 70):
            return "D"
        elif(nota < 60):
            return "F"
    else:
        return "Invalida"

print(letra_calificacion(95))     # A
print(letra_calificacion(90))     # A
print(letra_calificacion(89.9))   # B
print(letra_calificacion(70))     # C
print(letra_calificacion(59))     # F
print(letra_calificacion(0))      # F
print(letra_calificacion(105))    # Inválida
print(letra_calificacion(-3))     # Inválida