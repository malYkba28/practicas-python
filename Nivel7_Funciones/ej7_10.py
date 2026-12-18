# Ejercicio 7.10 Contar dígitos
# Crea una función contar_digitos(n) que devuelva cuántos dígitos tiene un número entero positivo

def contar_digitos(n):
    num = 0 
    if(n > 0 ):
        while(n != 0):
            n = n // 10
            num += 1
        return num
    else:
        num = 1
        return num

print(contar_digitos(7))        # 1
print(contar_digitos(45))       # 2
print(contar_digitos(1000))     # 4
print(contar_digitos(98765))    # 5
print(contar_digitos(0))        # 1