# Ejercicio 6.4 Adivina el número el número secreto es 37. Pide números hasta
# que el usuario lo adivine. En cada intento fallido di Más alto o Más bajo,
# y al final imprime en cuántos intentos lo logró. 
numero_secreto = 37
numero_propuesto = int(input("Ingresa el numero: "))
intentos = 1
if(numero_propuesto != numero_secreto):
    while(numero_propuesto != numero_secreto):
        if(numero_propuesto > numero_secreto):
            print("¡Casi! Es mas abajo")
        else:
            print("¡Casi! Es mas arriba")
        numero_propuesto = int(input("Ingresa el numero: "))
        intentos = intentos + 1 
        if(numero_propuesto == numero_secreto):
            print("¡Encontraste el numero secreto!")
            print(f"Numero de intentos: {intentos}")             
else:
    print("¡Encontraste el numero secreto!")
    print(f"Numero de intentos: {intentos}")