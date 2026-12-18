# Ejercicio 7.19 Contraseña segura Crea una función es_segura(password)
# que devuelva True si la contraseña cumple las dos reglas y False si no:
# tiene 8 caracteres o más,tiene al menos un número.
def es_segura(password):
    if(len(password) >= 8):
        for i in password:
            if(i.isdigit()):
                return True
        else:
            return False
    else:
        return False

contraseña = input("Ingresa la contraseña: ")
while(es_segura(contraseña) != True):
    print("Contraseña débil, intenta de nuevo")
    contraseña = input("Ingresa la contraseña: ")
print("Contraseña aceptada")