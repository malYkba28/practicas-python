# Ejercicio 4.5 Pide una contraseña hasta que el usuario escriba python123. Cuando la escriba bien, imprime Acceso concedido
contraseña = input("Ingresa la contraseña: ")
while(contraseña != "python123"):
    print("Acceso denegado")
    contraseña = input("Ingresa la contraseña: ")
print("Acceso concedido")