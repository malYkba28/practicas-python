# Ejercicio 5.6 Imprime los números del 1 al 30, pero:
# si el número es múltiplo de 3, imprime Fizz en lugar del número;
# si es múltiplo de 5, imprime Buzz;
# si es múltiplo de 3 y de 5 a la vez, imprime FizzBuzz.
for i in range(1,30 + 1):
    if((i % 3) == 0 and (i % 5) == 0):
        print("FizzBuzz")
    elif((i % 3) == 0):
        print("Fizz")
    elif((i % 5) == 0):
        print("Buzz")
    else:
        print(i) 