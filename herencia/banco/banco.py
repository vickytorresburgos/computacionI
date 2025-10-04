# clase padre = cuenta bancaria

# clase = caja de ahorro atributos = (titular, monto, numero)

# clase = c. corriente atributos = (limite de descubierto, titular, monto, numero)


# class CajaAhorro:
#     def __init__(self, titular, monto, numero, saldo):
#         self.__titular__ = titular
#         self.__saldo__ = monto
#         self.__numero__ = numero

#     def obtener_saldo(self):
#         return self.__saldo__
    
# class CuentaCorriente:
#     def __init__(self, titular, monto, numero, limite_descubierto):
#         self.__titular__ = titular
#         self.__saldo__ = monto
#         self.__numero__ = numero
#         self.__limite_descubierto__ = limite_descubierto

#     def obtener_saldo(self):
#         return self.__saldo__

# caja_ahorro_vale = CajaAhorro('Valentina',100000,'1234')
# caja_ahorro_celi = CajaAhorro('Celina',250,'5687')

# cuenta_corriente_vale = CuentaCorriente('Valentina',100000,'1234','58888')
# cuenta_corriente_celi = CuentaCorriente('Celina',250,'5687','98987979')



# class CuentaBancaria:
#     def __init__(self,titular, monto, numero):
#         self.__titular__ = titular
#         self.__saldo__ = monto
#         self.__numero__ = numero

#     def obtener_saldo(self):
#         return self.__saldo__
    
#     def deposito(self,monto_deposito):
#         self.__saldo__ += monto_deposito

# class CajaAhorro(CuentaBancaria):
#     pass

# class CuentaCorriente(CuentaBancaria):
#     def __init__(self, titular, monto, numero, limite_descubierto):
#         super().__init__(titular,monto,numero)
#         self.__limite_descubierto__ = limite_descubierto

# caja_ahorro_vale = CajaAhorro('Valentina',100000,'1234')
# caja_ahorro_celi = CajaAhorro('Celina',250,'5687')

# print(caja_ahorro_celi.obtener_saldo)
# print(caja_ahorro_vale.obtener_saldo)



# cuenta_corriente_vale = CuentaCorriente('Valentina',100000,'1234','58888')
# cuenta_corriente_celi = CuentaCorriente('Celina',250,'5687','98987979')



class CuentaBancaria:
    def retirar(self, monto_retiro):
        self.__saldo__ -= monto_retiro

class SaldoInsuficiente(Exception):
    def __init__(self, msg, saldo_actual):
        super().__init__(msg)
        self.__saldo_actual__ = saldo_actual

class CajaAhorro(CuentaBancaria):
    def retirar(self, monto_retiro):
        if self.__saldo__ - monto_retiro < 0:
            raise SaldoInsuficiente('no te alcanza, prueba otro monto',self.__saldo__)
        else:
            super().retirar(monto_retiro)

class CuentaCorriente(CuentaBancaria):
    def __init__(self, titular, monto, numero, limite_descubierto):
        super().__init__(titular, monto, numero)
        self.__limite_descubierto__ = limite_descubierto

    def retirar(self, monto_retiro):
        if self.__saldo__ - monto_retiro < -self.__limite_descubierto__:
            self.__saldo__ = -self.__limite_descubierto__
        else:
            super().retirar(monto_retiro)



cuenta_ahorro_gabi = CajaAhorro('Gabriel', 10000, '431432143')
print('inicio Caja ahorro Gabi', cuenta_ahorro_gabi.dame_saldo())
cuenta_ahorro_gabi.deposito(100)
cuenta_ahorro_gabi.deposito(200)
print('Luego deposito CA Gabi', cuenta_ahorro_gabi.dame_saldo())
cuenta_ahorro_gabi.retirar(10000)
print('Luego retiro CA Gabi', cuenta_ahorro_gabi.dame_saldo())
cuenta_ahorro_gabi.retirar(10000)
print('Luego segundo retiro CA Gabi', cuenta_ahorro_gabi.dame_saldo())

print('==================')

cuenta_corriente_elio = CuentaCorriente('Elio', 3000, '474563456', 5000)

print('inicio Cuenta corriente Elio', cuenta_corriente_elio.dame_saldo())
cuenta_corriente_elio.deposito(2000)
cuenta_corriente_elio.deposito(800)
print('Luego CC  Elio', cuenta_corriente_elio.dame_saldo())
cuenta_corriente_elio.retirar(5000)
print('Luego primer retiro CC Elio', cuenta_corriente_elio.dame_saldo())
cuenta_corriente_elio.retirar(5000)
print('Luego segundo retiro CC Elio', cuenta_corriente_elio.dame_saldo())

cuenta_corriente_elio.retirar(5000)
print('Luego tercer retiro retiro CC Elio', cuenta_corriente_elio.dame_saldo())