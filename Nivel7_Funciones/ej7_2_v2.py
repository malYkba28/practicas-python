# Ejercicio 7.2 Área Crea una función area_rectangulo(base, altura) 
# que devuelva el área con return, sin print adentro. En el programa 
# principal, pide la base y la altura, llama a la función e imprime el resultado.
def area_rectangulo(base, altura):
    return base * altura

base = float(input("Ingresa la base: "))
altura = float(input("Ingresa la altura: "))

print(f"Base: {base}")
print(f"Altura: {altura}")
print("Area: ", area_rectangulo(base, altura))