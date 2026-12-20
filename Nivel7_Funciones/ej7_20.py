# Ejercicio 7.20 Tabla de conversión de moneda Crea una función 
# pesos_a_dolares(pesos, tipo_cambio=20) que devuelva cuántos 
# dólares son. Si no se indica el tipo de cambio, usa 20 pesos por dólar.
def pesos_a_dolares(pesos, tipo_cambio = 20):
    return pesos / tipo_cambio

tipo_cambio = float(input("Ingresa el tipo de cambio: $"))
for i in range(100, 1000 + 1, 100):
    print(f"${i} MXN = ${pesos_a_dolares(i, tipo_cambio):.2f} USD")