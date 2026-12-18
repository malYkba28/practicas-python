# Ejercicio 2.3 Pide la distancia en km y la velocidad en km/h. Imprime cuántas horas tardas en el viaje.
distancia = float(input("Ingresa la distancia en kilometros: "))
velociadad = float(input("Ingresa la velocidad en kilometros: "))
tiempo = distancia / velociadad
print(f"Tiempo: {tiempo} horas")