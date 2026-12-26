# Ejercicio 8.11 Palabras de una frase
# Crea una función contar_palabras(frase) que devuelva cuántas palabras tiene la frase.
# Crea una función palabra_mas_larga(frase) que devuelva la palabra con más letras.
# Si hay empate, devuelve la primera que aparezca.
# Usa .split() en las dos.
def contar_palabras(frase):
    palabras = frase.split()
    return len(palabras)

def palabra_mas_larga(frase):
    palabras = frase.split()
    mas_larga = palabras[0]
    for palabra in palabras:
        if len(palabra) > len(mas_larga):
            mas_larga = palabra
    return mas_larga

frase1 = "me gusta programar en python"
frase2 = "hola"
frase3 = "el sol y la luna"

print(contar_palabras(frase1))     # 5
print(contar_palabras(frase2))     # 1
print(palabra_mas_larga(frase1))   # programar
print(palabra_mas_larga(frase2))   # hola
print(palabra_mas_larga(frase3))   # luna