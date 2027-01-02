# Ejercicio 9.3 - Cuenta bancaria
# Clase Cuenta
# __init__ recibe: titular. El saldo empieza en 0 (no se recibe)
#
# depositar(self, cantidad)
#   si la cantidad es mayor que 0 -> la suma al saldo
#   si no -> imprime "Cantidad invalida" (sin return)
# retirar(self, cantidad)
#   si la cantidad es menor o igual al saldo -> la resta del saldo
#   si no -> imprime "Saldo insuficiente" (sin return)
# mostrar_saldo(self)
#   imprime "Saldo de <titular>: $<saldo>" (sin return)
#
# Programa (sin input, llamadas fijas en este orden):
# crea una cuenta de "Kevin"
# mostrar saldo
# depositar 500 y mostrar saldo
# retirar 200 y mostrar saldo
# retirar 1000 y mostrar saldo
# depositar -50 y mostrar saldo
class Cuenta:
    def __init__(self, titular):
        self.titular = titular
        self.saldo = 0

    def depositar(self, cantidad):
        if (cantidad > 0):
            self.saldo += cantidad
        else:
            print("Cantidad invalida")

    def retirar(self, cantidad):
        if (cantidad <= self.saldo):
            self.saldo -= cantidad
        else:
            print("Saldo insuficiente")

    def mostrar_saldo(self):
        print(f"Saldo de {self.titular}: ${self.saldo}")

cuenta_1 = Cuenta("Kevin")
cuenta_1.mostrar_saldo()
cuenta_1.depositar(500)
cuenta_1.mostrar_saldo()
cuenta_1.retirar(200)
cuenta_1.mostrar_saldo()
cuenta_1.retirar(1000)
cuenta_1.mostrar_saldo()
cuenta_1.depositar(-50)
cuenta_1.mostrar_saldo()