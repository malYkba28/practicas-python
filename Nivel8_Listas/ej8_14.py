# Ejercicio 8.14 - Registro de gastos
# Crea dos listas vacias: conceptos y montos
# Con un while, pide el concepto del gasto (por ejemplo: comida)
# Si el usuario escribe "fin", el bucle termina
# Si no, pide el monto del gasto (float)
# Agrega el concepto a la lista conceptos y el monto a la lista montos
#
# Crea estas funciones:
# total(montos) -> regresa la suma de todos los montos
# mas_alto(conceptos, montos) -> regresa el CONCEPTO del gasto mas alto
# promedio(montos) -> regresa el promedio de los montos
#
# Al terminar de registrar:
# Si no hay gastos, muestra "No registraste gastos"
# Si hay gastos, muestra el total, el gasto mas alto y el promedio
conceptos = []
montos = []

concepto_de_gasto = input("Ingrese el concepto del gasto: ").lower()
while(concepto_de_gasto != "fin"):
    dinero_gastado = float(input("Ingresa el dinero gastado: $"))
    conceptos.append(concepto_de_gasto)
    montos.append(dinero_gastado)
    concepto_de_gasto = input("Ingrese el concepto del gasto: ").lower()

def total(montos):
    return sum(montos)# suma todos los montos 

def mas_alto(conceptos, montos):
    mas_alto = max(montos)# almacena el monto mas alto
    posicion = montos.index(mas_alto)# almacena la pocicion del monto mas alto
    return conceptos[posicion]# regresa el concepto en esa posicion del mas alto

def promedio(montos):
    suma = total(montos)
    cantidad = len(montos)
    return suma / cantidad

if len(montos) == 0:# pregunta si no hay nada en esa lista
    print("No registraste gastos")
else:
    print(f"El total es: ${total(montos):.2f}")
    print(f"El gasto mas alto es: {mas_alto(conceptos, montos)}")
    print(f"El promedio de los gastos es de: ${promedio(montos):.2f}")