# Ejercicio 11 Año bisiesto
# Crea una función es_bisiesto(anio) que devuelva True si el año es bisiesto y False si no. Un año es bisiesto si:
# es divisible entre 4,
# excepto si también es divisible entre 100,
# a menos que también sea divisible entre 400.
def es_bisiesto(año):
    if año % 400 == 0:
        return True
    elif año % 100 == 0:
        return False
    elif año % 4 == 0:
        return True
    else:
        return False
    
print(es_bisiesto(2024))   # True   (divisible entre 4)
print(es_bisiesto(2023))   # False  (no es divisible entre 4)
print(es_bisiesto(1900))   # False  (divisible entre 100, pero no entre 400)
print(es_bisiesto(2000))   # True   (divisible entre 400)
print(es_bisiesto(2100))   # False
print(es_bisiesto(1600))   # True