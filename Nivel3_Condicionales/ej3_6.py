# Ejercicio 3.6 Pide la distancia de un viaje en km y la velocidad en km/h.
# Si la velocidad es 0 o negativa, muestra un mensaje de error. Si es mayor 
# que 0, calcula e imprime cuántas horas dura el viaje.
distancia = float(input("Ingresa la distancia en km: "))
velocidad = float(input("Ingresa la velocidad en km/h: "))
if(velocidad > 0):
    if( distancia > 0):
        horas = distancia / velocidad
        print(f"Distancia: {distancia}")
        print(f"Velocidad: {velocidad}")
        print(f"Horas: {horas}")
    else:
        print("Distancia incorrecta, debe ser mayor que 0")
else:
    print("Velocidad incorrecta, debe ser mayor que 0")