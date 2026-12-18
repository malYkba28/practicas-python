# Ejercicio 1.3 Pide una temperatura en °C y conviértela a °F con la fórmula F = C × 9/5 + 32
celcius = float(input("Ingresa la temperatura en C* a convertir en F*= "))
farenheit = celcius * (9/5) + 32
print(f"C*={celcius}")
print(f"F*={farenheit}")