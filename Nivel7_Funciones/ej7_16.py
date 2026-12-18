# Ejercicio 7..16 Conversión de tiempo Crea tres funciones:
#horas_a_minutos(horas): devuelve cuántos minutos son. (1 hora = 60 minutos)
#minutos_a_segundos(minutos): devuelve cuántos segundos son. (1 minuto = 60 segundos)
#horas_a_segundos(horas): devuelve cuántos segundos son, usando las dos funciones anteriores (sin escribir el cálculo otra vez).
def horas_a_minutos(horas):
    return horas * 60

def minutos_a_segundos(minutos):
    return minutos * 60

def horas_a_segundos(horas):
    minutos = horas_a_minutos(horas)
    segundos = minutos_a_segundos(minutos)
    return segundos

h = float(input("Cuantas horas quieres convertir: "))
h_m = horas_a_minutos(h)
h_s = horas_a_segundos(h)
print(f"Horas a minutos: {h_m}")
print(f"Minutos a segundos: {h_s}")