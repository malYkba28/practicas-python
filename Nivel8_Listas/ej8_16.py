# Ejercicio 8.16 - Descuento en la tienda
# Crea estas funciones:
# mostrar_productos(productos, precios) -> muestra cada producto con su precio
# aplicar_descuento(precios, porcentaje) -> CAMBIA cada precio de la lista
# precios, restandole el porcentaje de descuento
# (no crea una lista nueva, modifica la misma)
#
# En el programa:
# Muestra los productos con sus precios originales
# Pide el porcentaje de descuento (int)
# Debe estar entre 0 y 100, si no, muestra "Porcentaje invalido"
# y vuelve a pedirlo hasta que sea valido
# Aplica el descuento
# Muestra los productos con sus precios nuevos
productos = ["Teclado", "Mouse", "Audifonos", "Monitor"]
precios = [100, 250, 80, 400]

def mostrar_productos(productos, precios):
    for i in range(len(productos)):
        print(f"{i + 1} {productos[i]} ${precios[i]}")

def aplicar_descuento(precios, porcentaje):
    for i in range(len(precios)):
        precios[i] = precios[i] - (precios[i] * (porcentaje / 100))
    
mostrar_productos(productos, precios)
descuento = int(input("Ingresa el descuento: "))
while(descuento < 0 or descuento > 100):
    print("Descuento invalido")
    descuento = int(input("Ingresa el descuento: "))
aplicar_descuento(precios, descuento)
mostrar_productos(productos, precios)