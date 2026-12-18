# Ejercicio 5.5 Pide una palabra e imprime cuántas vocales tiene.
palabra = input("Ingresa la palabra: ").lower()
vocales = 0
for letra in palabra:
    if(letra == "a" or letra == "e" or letra == "i" or letra == "o" or letra == "u"):
        vocales += 1    
print(f"Numero de vocales: {vocales}")