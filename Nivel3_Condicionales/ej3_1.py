# Ejercicio 3.1 Pide un número y di si es positivo, negativo o cero.
numero = int(input("Ingresa el numero: "))
if(numero > 0):
    print(f"Numero {numero} \n Es positivo")
elif(numero == 0):
    print(f"Numero {numero} \n Es cero")
else: 
    print(f"Numero {numero} \n Es negativo")