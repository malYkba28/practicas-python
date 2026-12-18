# Ejercicio 3.5 Pide dos números y di cuál es mayor, o si son iguales
num1 = int(input("Ingresa el primer numero: "))
num2 = int(input("Ingresa el segundo numero: "))
if(num1 > num2):
    print(f"{num1} es mayor que {num2}")
elif(num2 > num1):
    print(f"{num2} es mayor que {num1}")
elif(num1 == num2):
    print("Son iguales")