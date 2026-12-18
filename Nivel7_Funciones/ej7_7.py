# Ejercicio 7.7 Categoría de IMC Crea una función categoria_imc(peso, estatura) que calcule el IMC y devuelva un texto con la categoría:
# IMC = peso ÷ estatura²
# menor que 18.5 → "Bajo peso"
# de 18.5 a menos de 25 → "Normal"
# de 25 a menos de 30 → "Sobrepeso"
# 30 o más → "Obesidad"
def categoria_imc(peso, estatura):
    imc = peso / (estatura ** 2) #estatura^2
    if(imc < 18.5):
        mensaje = (f"IMC: {imc} Bajo Peso")
        return mensaje
    if(imc >= 18.5 and imc < 25):
        mensaje = (f"IMC: {imc} Normal")
        return mensaje
    if(imc >= 25 and imc < 30):
        mensaje = (f"IMC: {imc} Sobrepeso")
        return mensaje
    if(imc >= 30):
        mensaje = (f"IMC: {imc} Obesidad")
        return mensaje

print(categoria_imc(18.5, 1))   # IMC = 18.5 → debería ser Normal
print(categoria_imc(25, 1))     # IMC = 25.0 → debería ser Sobrepeso