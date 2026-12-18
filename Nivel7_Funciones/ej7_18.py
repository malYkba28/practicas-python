# Ejercicio 7.18Clima de la semana Crea dos funciones:
# clasificar_temperatura(t): devuelve un texto según la temperatura:
# menor que 15 → "Frío"
# de 15 a menos de 28 → "Templado"
# 28 o más → "Caluroso"
# promedio(suma, cantidad): devuelve la suma dividida entre la cantidad.
def clasificar_temperatura(t):
    if(t < 15):
        return "Frio"
    elif(t < 28):
        return "Templado"
    else:
        return "Caluroso"

def promedio(suma, cantidad):
    return suma / cantidad

suma = 0
frio = 0
templado = 0
caluroso = 0

for i in range(1, 8):
    temperatura = float(input(f"Ingresa la temperatura del dia {i}: "))
    print(f"Dia {i}: {clasificar_temperatura(temperatura)}")
    suma += temperatura
    if(clasificar_temperatura(temperatura) == "Frio"):
        frio += 1
    elif(clasificar_temperatura(temperatura) == "Templado"):
        templado += 1
    else:
        caluroso += 1

print(f"Dias frios: {frio}")
print(f"Dias templado: {templado}")
print(f"Dias calurosos: {caluroso}")
print(f"Promedio de la semana: {promedio(suma,7):.1f}")