# Ejercicio 7.13 Taquilla de cine Crea una función precio_boleto(edad, dia="lunes") que devuelva el precio de un boleto:
# menores de 12 años → $50
# de 12 a 59 años → $80
# 60 años o más → $40
# si el dia es "miercoles", todos los boletos tienen 50 % de descuento
def precio_boleto(edad, dia="lunes"):
    if edad < 12:
        precio = 50
    elif edad < 60:
        precio = 80
    else:
        precio = 40
    if dia.lower() == "miercoles":
        precio = precio * 0.5
        
    return precio

total = 0
dia = input("Ingresa el dia: ").lower()
numero_personas = int(input("Ingresa el numero de personas: "))
for i in range(1,numero_personas + 1):
    edad = int(input(f"Ingresa la edad de la persona {i}: "))
    total = total + precio_boleto(edad,dia)    
print(f"Total a pagar: ${total:.2f}")