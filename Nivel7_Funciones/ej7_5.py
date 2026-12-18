# Ejercicio 7.5 Convertidor de temperatura Crea una función convertir(valor, unidad="C"):
# si unidad es "C", el valor está en Celsius y la función devuelve los grados Fahrenheit;
# si unidad es "F", el valor está en Fahrenheit y devuelve los grados Celsius.
def convertir(valor, unidad="C"):
    unidad = unidad.upper()          # "c" → "C", "f" → "F"
    if unidad == "C":
        return valor * 9/5 + 32
    elif unidad == "F":
        return (valor - 32) * 5/9
    else:
        print(f"Unidad no válida: {unidad}")
        return None

print(convertir(100, "c"))   
print(convertir(212, "f"))   
print(convertir(100, "K"))   