import unittest
from banco import CajaAhorro, CuentaCorriente

class TestCajaAhorro(unittest.TestCase):
    def setUp(self):
        self.cuenta = CajaAhorro('Gabriel', 10000, '431432143')

    def test_deposito(self):
        self.cuenta.deposito(100)
        self.assertEqual(self.cuenta.dame_saldo(), 10100)

    def test_retiro_suficiente(self):
        self.cuenta.retirar(5000)
        self.assertEqual(self.cuenta.dame_saldo(), 5000)

    def test_retiro_insuficiente(self):
        # Intenta retirar más de lo que hay
        self.cuenta.retirar(15000)
        self.assertEqual(self.cuenta.dame_saldo(), 10000)

class TestCuentaCorriente(unittest.TestCase):
    def setUp(self):
        self.cuenta = CuentaCorriente('Elio', 3000, '474563456', 5000)

    def test_deposito(self):
        self.cuenta.deposito(2000)
        self.assertEqual(self.cuenta.dame_saldo(), 5000)

    def test_retiro_en_descubierto(self):
        # Intenta retirar más de lo que hay y dentro del límite de descubierto
        self.cuenta.retirar(6000)
        self.assertEqual(self.cuenta.dame_saldo(), -3000)

    def test_retiro_fuera_descubierto(self):
        # Intenta retirar más de lo que hay y fuera del límite de descubierto
        self.cuenta.retirar(10000)
        self.assertEqual(self.cuenta.dame_saldo(), -5000)

if __name__ == '__main__':
    unittest.main()