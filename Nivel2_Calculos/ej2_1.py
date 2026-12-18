# Ejercicio 2.1 Pide tu edad e imprime cuántos meses y cuántos días has vivido, aproximadamente (usa 365 días por año).
edad = int(input("Ingresa tu edad: "))
dias = edad * 365
meses = edad * 12
print(f"Edad {edad} años")
print(f"Meses {meses}")
print(f"Dias {dias}")