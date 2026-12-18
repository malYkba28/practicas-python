# Ejercicio 6.3 Pide un número y di si es primo. Un número primo es mayor que 1 y solo es divisible entre 1 y entre sí mismo
numero = int(input("Ingresa el numero: "))
if(numero > 1):
    divisores = 0
    for i in range(2,numero):
        if((numero % i) == 0):
            divisores = divisores + 1
    if(divisores == 0):
        print(f"El numero {numero} es primo")
    else:
        print(f"El numero {numero} no es primo")
else:
    print("Debe ser mayor de 1")