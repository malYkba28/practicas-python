# Ejercicio 3.4 Pide una calificación del 0 al 10 e imprime:
# 9 a 10 → Excelente || 7 a 8.9 → Aprobado || 0 a 6.9 → Reprobado
# cualquier otro número → Calificación inválida
calificacion = float(input("Ingrese su calificacion: "))
if(calificacion <= 10 and calificacion >= 0):
    if(calificacion >= 9 and calificacion <= 10):
            print(f"Calificacion: {calificacion} es Excelente")
    elif(calificacion >= 7 and calificacion < 9):
            print(f"Calificacion: {calificacion} es Aprobado")
    elif(calificacion >= 0 and calificacion < 7):
            print(f"Calificacion: {calificacion} es Reprobado")
else:
    print("Calificacion invalida")