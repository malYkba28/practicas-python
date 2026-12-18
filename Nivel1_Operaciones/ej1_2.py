# Ejercicio 1.2 Pide el precio de un producto e imprime cuánto cuesta con 16 % de IVA
costo = float(input("Ingresa el costo del articulo:"))
iva = costo * 0.16
print(f"Con IVA es {costo + iva}")