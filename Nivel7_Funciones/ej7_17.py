# Ejercicio 7.17 Ticket de tienda Crea tres funciones:
# subtotal(precio, cantidad): devuelve precio × cantidad.
# aplicar_descuento(monto, porcentaje): devuelve el monto con el descuento aplicado. (aplicar_descuento(200, 10) → 180.0)
# total_producto(precio, cantidad, descuento=0): devuelve el total de un producto usando las dos funciones anteriores.
def subtotal(precio, cantidad):
    return precio * cantidad

def aplicar_descuento(monto, porcentaje):
    return monto - (monto *(porcentaje / 100))

def total_producto(precio, cantidad, descuento = 0):
    sub = subtotal(precio, cantidad)
    ap = aplicar_descuento(sub, descuento)
    return ap

acumulador = 0
cantidad_productos = int(input("Ingresa cuantos productos compraran: "))
for i in range(1, cantidad_productos + 1):
    precio = float(input(f"Ingresa el precio del producto {i}: "))
    cantidad = int(input(f"Ingresa la cantidad del producto {i}: "))
    descuento = float(input(f"Ingrese el descuento del producto {i}: "))
    acumulador += total_producto(precio, cantidad, descuento)

print(f"Total a pagar: ${acumulador:.2f}")