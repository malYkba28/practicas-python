# Ejercicio 7.4 El mayor de tres Crea una función mayor_de_tres(a, b, c) que devuelva el mayor de los tres números, sin usar max()
def mayor_de_tres(a, b, c):
    if a > b:
        if a == c:
            return a
        if a > c:
            return a
        else:
            return c
    elif b > a:
        if b == c:
            return b
        if b > c:
            return b
        else:
            return c
    else:               
        if a >= c:
            return a
        else:
            return c

print(mayor_de_tres(3, 9, 5))     
print(mayor_de_tres(10, 2, 7))    
print(mayor_de_tres(1, 4, 8))     
print(mayor_de_tres(6, 6, 2))     
print(mayor_de_tres(-3, -1, -7))  
print(mayor_de_tres(5, 2, 9))     
print(mayor_de_tres(2, 2, 9))     
print(mayor_de_tres(9, 3, 3))     
print(mayor_de_tres(1, 9, 1))     