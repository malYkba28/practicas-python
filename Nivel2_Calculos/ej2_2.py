# Ejercicio 2.2 Pide cuánto cuesta un taco y cuántos vas a comprar. Imprime el total y el cambio si pagas con $200.
dinero = int(input("Cuanto dinero trae: "))
precioTaco = float(input("Que precio tienen los tacos: "))
cantidadTacos = int(input("Cuantos tacos llevara: "))
precioTotal = precioTaco * cantidadTacos
if (precioTotal > dinero):
    print(f"Le hacen falta ${precioTotal - dinero:.2f}")
else: 
    print(f"Total ${precioTotal:.2f}")
    print(f"Le sobran ${(dinero - precioTotal):.2f}")