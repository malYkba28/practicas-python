# Ejercicio 6.6 Calculadora con menú
print("1) Sumar")
print("2) Restar")
print("3) Multiplicar")
print("4) Dividir")
print("5) Salir")
opcion = int(input("Ingresa la opcion que quieres seleccionar: "))
while(opcion != 5):
    match opcion:
        case 1:
            num1 = float(input("Ingresa el numero: "))
            num2 = float(input("Ingresa el numero: "))
            resultado = num1 + num2
            print(f"{num1} + {num2} = {resultado}")
        case 2: 
            num1 = float(input("Ingresa el numero: "))
            num2 = float(input("Ingresa el numero: "))
            resultado = num1 - num2
            print(f"{num1} - {num2} = {resultado}")
        case 3:
            num1 = float(input("Ingresa el numero: "))
            num2 = float(input("Ingresa el numero: "))
            resultado = num1 * num2
            print(f"{num1} x {num2} = {resultado}")
        case 4: 
            num1 = float(input("Ingresa el numerador: "))
            num2 = float(input("Ingresa el denominador: ")) 
            while(num2 == 0 ):
                print("No se puede dividir el numerador entre 0")
                num2 = float(input("Ingresa el denominador: ")) 
            resultado = num1 / num2
            print(f"{num1} / {num2} = {resultado}")
        case _:
            print("Opcion Invalida")
    print("<>" * 30)
    print("1) Sumar")
    print("2) Restar")
    print("3) Multiplicar")
    print("4) Dividir")
    print("5) Salir")
    opcion = int(input("Ingresa la opcion que quieres seleccionar: "))
print("Usted selecciono la opcion de salir")
print("Muchas gracias por su preferencia :D")