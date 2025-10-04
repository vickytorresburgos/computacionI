class BaseDeDatosProductos:
    def __init__(self):
        self.__base_datos__ = {}

    def agrega_productos(self, producto):
        self.__base_datos__[producto.codigo_de_barras] = producto
    
    def busca_producto(self,codigo_de_barras):
        return self.__base_datos__[codigo_de_barras]
