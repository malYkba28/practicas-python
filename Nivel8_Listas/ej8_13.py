# Ejercicio 8.13 Tienda con listas paralelas
# Crea una función mostrar_productos(productos, precios) que imprima cada producto con su precio.
# Crea una función total(precios) que devuelva la suma de todos los precios.
# Crea una función mas_caro(productos, precios) que devuelva el NOMBRE del producto más caro.
# Crea una función baratos(productos, precios, limite) que devuelva una NUEVA lista con los
# nombres de los productos que cuesten menos que el límite.
productos = ["Teclado", "Mouse", "Monitor", "USB", "Audifonos"]
precios = [450, 250, 3200, 120, 800]

def mostrar_productos(productos, precios):
    for i in range(len(productos)):# genera cuantas posiciones hay 
        print(f"{productos[i]}: ${precios[i]}")

def total(precios):
    suma = 0 
    for i in range(len(precios)):
        suma += precios[i]
    return suma

def mas_caro(productos, precios):
    mas_caro = max(precios)# toma el mas alto de todos los precios
    posicion = precios.index(mas_caro)# almacena la posicion con el index del mas caro
    return productos[posicion]# retorna el puro nombre del producto en esa posicion 

def baratos(productos, precios, limite):
    lista_baratos = []
    for i in range(len(precios)):# genera cuantas posiciones hay en este caso son 5 
        if precios[i] < limite:
            lista_baratos.append(productos[i])
    return lista_baratos


mostrar_productos(productos, precios)
print(f"Dinero total: ${total(precios)}")
print(f"Mas caro: {mas_caro(productos,precios)}")
print(baratos(productos, precios, 500))
print(baratos(productos, precios, 100))