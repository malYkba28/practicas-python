# Ejercicio 7.3 ¿Es par? Crea una función es_par(n) que devuelva True si n es par y False si no. 
# Después úsala dentro de un for para imprimir solo los pares del 1 al 20.
def es_par(num):
    if((num % 2) == 0):
        return True
    else:
        return False

for i in range(1,21):
    if(es_par(i)):
        print(i)