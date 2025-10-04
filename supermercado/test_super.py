import unittest
from super import Producto, ProductosComprados, Compra

class TestProducto(unittest.TestCase):
    def test_crear_producto(self):
        producto = Producto('123','fideos',450)
        self.assertEqual(producto.__codigo_de_barras__,'123')
        self.assertEqual(producto.__nombre__, 'fideos')
        self.assertEqual(producto.__precio__,450)
        self.assertEqual(producto.__promo_lleva__,1)
        self.assertEqual(producto.__promo_paga__,1)

class TestProductosComprados(unittest.TestCase):
    def test_cantidad_final_pagar_1_1(self):
        producto = Producto('123','fideos',450)
        productos_comprados = ProductosComprados(producto,1)
        self.assertEqual(productos_comprados.cantidad_final_pagar,1)

    def test_cantidad_final_pagar_2_1(self):
        producto1 = Producto('123','fideos',450, promo_lleva = 2, promo_paga = 1)
        productos_comprados = ProductosComprados(producto1,2)
        self.assertEqual(productos_comprados.cantidad_final_pagar,1)

    def test_cantidad_final_pagar_4_2(self):
        producto = Producto("123456789", "Yerba", 3000, promo_lleva=2, promo_paga=1)
        productos_comprados = ProductosComprados(producto, 4)
        self.assertEqual(productos_comprados.cantidad_final_pagar, 2)

    def test_cantidad_final_pagar_5_2(self):
        producto = Producto("123456789", "Yerba", 3000, promo_lleva=2, promo_paga=1)
        productos_comprados = ProductosComprados(producto, 5)
        self.assertEqual(productos_comprados.cantidad_final_pagar, 3)

    def test_cantidad_final_pagar_3_2_simple(self):
        producto1 = Producto('123','fideos',450, promo_lleva = 3, promo_paga = 2)
        productos_comprados = ProductosComprados(producto1,3)
        self.assertEqual(productos_comprados.cantidad_final_pagar,2)
    
    def test_cantidad_final_pagar_3_2_complex(self):
        producto1 = Producto('123','fideos',450, promo_lleva = 6, promo_paga = 4)
        productos_comprados = ProductosComprados(producto1,6)
        self.assertEqual(productos_comprados.cantidad_final_pagar,4)

    def test_cantidad_final_pagar_3_2_resto(self):
        producto1 = Producto('123','fideos',450, promo_lleva = 3, promo_paga = 2)
        productos_comprados = ProductosComprados(producto1,7)
        self.assertEqual(productos_comprados.cantidad_final_pagar,5)

    def test_calcular_total(self):
        producto1 = Producto('123','fideos',450, promo_lleva = 3, promo_paga = 3)
        productos_comprados = ProductosComprados(producto1,3)
        self.assertEqual(productos_comprados.calcular_total(),1350)

class TestCompra(unittest.TestCase):
    def test_crear_compra(self):
        compra = Compra()
        producto = Producto('123','fideos',450)
        productos_comprados = ProductosComprados(producto,2)
        compra.agregar_producto(productos_comprados)
        self.assertEqual(len(compra.__productos_comprados__),1)
        self.assertEqual(compra.__productos_comprados__[0].calcular_total(),900)

    def test_total(self):
        compra = Compra()
        producto1 = Producto('123','fideos',450)
        productos_comprados1 = ProductosComprados(producto1,1)
        compra.agregar_producto(productos_comprados1)

        producto2 = Producto('456','azucar',300)
        productos_comprados2 = ProductosComprados(producto2,1)
        compra.agregar_producto(productos_comprados2)
        self.assertEqual(compra.total,450+300)
if __name__ == '__main__':
    unittest.main()

