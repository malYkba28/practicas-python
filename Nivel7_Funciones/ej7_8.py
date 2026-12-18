# Ejercicio 7.8 Pago con horas extra
# Crea una función calcular_pago(horas, tarifa, extra=1.5) que devuelva el pago de una semana de trabajo:
# las primeras 40 horas se pagan a la tarifa normal;
# cada hora después de 40 se paga a la tarifa multiplicada por extra (por defecto, 1.5 veces).
def calcular_pago(horas,tarifa, extra=1.5):
    if(horas <= 40):
        return horas * tarifa
    else:
        horas_extra = horas - 40
        tarifa_base = (horas - horas_extra)* tarifa
        tarifa_extra = (horas_extra * tarifa) * extra
        return tarifa_base + tarifa_extra
    
print(calcular_pago(40, 100))       # 4000.0
print(calcular_pago(45, 100))       # 4750.0
print(calcular_pago(30, 80))        # 2400.0
print(calcular_pago(50, 100, 2))    # 6000.0
print(calcular_pago(0, 100))        # 0.0
