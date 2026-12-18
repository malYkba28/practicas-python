# Ejercicio 7.6 Total de compra
# Crea una función calcular_total(precio, cantidad, descuento=0) que devuelva el total a pagar:
# multiplica el precio por la cantidad;
# aplica el descuento, que es un porcentaje (10 significa 10 %);
# si no se indica descuento, no se descuenta nada.
def calcular_total(precio, cantidad, descuento = 0):
    if(descuento > 0):
        total = precio * cantidad
        menos = total * (descuento / 100)
        precioFinal = total - menos
        return precioFinal
    if(descuento == 0):
        return precio * cantidad

print(calcular_total(50, 2))          
print(calcular_total(50, 2, 10))      
print(calcular_total(200, 1, 25))     
print(calcular_total(15, 4, 50))      
print(calcular_total(99, 0, 20))      
print(calcular_total(100, 1, 0.5))