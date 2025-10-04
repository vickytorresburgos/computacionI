from super import Producto, ProductosComprados, Compra
from baseproductos import BaseDeDatosProductos

base_datos_productos = BaseDeDatosProductos()
base_datos_productos.agrega_productos(Producto('123','fideos',450))
base_datos_productos.agrega_productos(Producto('456','yerba',300))
base_datos_productos.agrega_productos(Producto('789','azucar',200))

compra = Compra()

while True:
    try:
        codigo_barras = input('ingrese codigo de barras o la palabra FIN: ')
        if codigo_barras == 'FIN':
            break
        cantidad = int(input('cantidad: '))
        producto = base_datos_productos.busca_producto(codigo_barras)
        producto_comprado = ProductosComprados(producto, cantidad)
        compra.agregar_producto(producto_comprado)
        print(compra)
    except:
        print('error')

print('total a pagar: ')
print(compra.total)