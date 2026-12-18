# Ejercicio 7.14 Calculadora con funciones
#sumar(a, b), restar(a, b), multiplicar(a, b) y dividir(a, b): cada una devuelve el resultado.
#dividir debe devolver None si b es 0.
#pedir_numero(mensaje): pide un número con ese mensaje y lo devuelve como float.
#mostrar_menu(): solo imprime el menú.
def sumar(a,b):
    return a + b

def restar(a,b):
    return a - b

def multiplicar(a,b):
    return a * b

def dividir(a,b):
    return a / b

def mostrar_menu():
    print("1) Sumar")
    print("2) Restar")
    print("3) Multiplicar")
    print("4) Dividir")
    print("5) Salir")

def menu():
    mostrar_menu()
    opcion = int(input("Ingresa la opcion: "))
    while(opcion != 5):
        match opcion:
            case 1:
                num1 = float(input("Ingresa el numero 1: "))
                num2 = float(input("Ingresa el numero 2: "))
                print(f"Resultado: {sumar(num1,num2)}")
            case 2:
                num1 = float(input("Ingresa el numero 1: "))
                num2 = float(input("Ingresa el numero 2: "))
                print(f"Resultado: {restar(num1,num2)}")
            case 3:
                num1 = float(input("Ingresa el numero 1: "))
                num2 = float(input("Ingresa el numero 2: "))
                print(f"Resultado: {multiplicar(num1,num2)}")
            case 4:
                num1 = float(input("Ingresa el numero 1: "))
                num2 = float(input("Ingresa el numero 2: "))
                while(num2 == 0):
                    print("No se puede dividir entre 0")
                    num2 = float(input("Ingresa el numero 2 nuevamente: "))
                print(f"Resultado: {dividir(num1,num2)}")
            case _:
                print("Opcion invalida")
        mostrar_menu()
        opcion = int(input("Ingresa la opcion: "))
    print("Gracias, Hasta luego")

menu()