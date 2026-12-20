# Ejercicio 7.21Meta de ahorro Crea una función meses_para_meta(meta, ahorro_mensual)
# que devuelva cuántos meses se necesitan para juntar la meta, si cada mes se ahorra ahorro_mensual.
# La función debe usar un while: empieza con 0 ahorrado y 0 meses, y en cada vuelta 
# suma el ahorro del mes y cuenta un mes más, hasta que lo ahorrado llegue a la meta o la pase.
#Después, en el programa principal, pide la meta y el ahorro mensual e imprime cuántos meses tardará.
def meses_para_meta(meta, ahorro_mensual):
    ahorrado = 0 
    meses = 0
    while(ahorrado < meta):
        meses += 1
        ahorrado += ahorro_mensual
    return meses

meta = float(input("Ingresa la meta que quieres lograr: $"))
ahorro_mensual = float(input("Ingresa cuando dinero ingresaras por mes: $"))
print(f"Necesitas {meses_para_meta(meta, ahorro_mensual)} meses para llegar a tu meta")