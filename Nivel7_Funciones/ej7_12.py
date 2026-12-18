# Ejercicio 7.12 ¿Aprobado?
# Crea una función resultado(calificacion) que devuelva "Aprobado" si la calificación es 6 o más, y "Reprobado" si es menor que 6.
# Después, en el programa principal, pide una calificación con input(), llama a la función e imprime el resultado.
def resultado(calificacion):
    if(calificacion >= 6):
        return "Aprobado"
    else:
        return "Reprobado"

print(resultado(8))     # Aprobado
print(resultado(6))     # Aprobado
print(resultado(5.9))   # Reprobado
print(resultado(0))     # Reprobado

calificacion = float(input("Ingresa la calificacion: "))
print(resultado(calificacion))