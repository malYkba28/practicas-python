# Ejercicio 4.6 Pide una contraseña hasta que el usuario escriba python123, con un máximo de 3 intentos
contador = 1
print(f"Intento {contador}")
contraseña = input("Ingresa la contraseña: ")
while(contraseña != "python123" and contador < 3):  
        contador = contador + 1
        print("Contraseña incorrecta")
        print(f"Intento {contador}")
        contraseña = input("Ingresa la contraseña: ") 
if(contraseña != "python123"):
    print("Cuenta Bloqueada")
else:
    print("Acceso Concedido")