import unittest
from baseproductos import BaseDeDatosProductos
from super import Producto

class TestBaseDeDatosProducto(unittest.TestCase):
    def test_agrega_producto(self):
        producto = Producto('123','producto',450)
        base_datos = BaseDeDatosProductos()
        base_datos.agrega_productos(producto)
        self.assertIn('123',base_datos.__base_datos__)
        self.assertEqual(base_datos.__base_datos__['123'],producto)

    def test_busca_producto(self):
        producto1 = Producto('456','producto1',200)
        producto2 = Producto('789','producto2',300)
        base_datos = BaseDeDatosProductos()
        base_datos.agrega_productos(producto1)
        base_datos.agrega_productos(producto2)
        self.assertEqual(base_datos.busca_producto('456'),producto1)
        self.assertEqual(base_datos.busca_producto('789'),producto2)

    def test_busca_producto_inexistente(self):
        base_datos = BaseDeDatosProductos()
        with self.assertRaises(KeyError):
            base_datos.busca_producto('459')

if __name__ == '__main__':
    unittest.main()