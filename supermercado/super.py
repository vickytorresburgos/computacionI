# @property para crear propiedades de clase, 
# permitiendo que se puedan definir métodos que se comportan como atributos

class Producto:
    def __init__(self,codigo_de_barras,nombre,precio, promo_lleva = 1, promo_paga = 1):
        self.__codigo_de_barras__= codigo_de_barras
        self.__nombre__= nombre
        self.__precio__= precio
        self.__promo_lleva__ = promo_lleva
        self.__promo_paga__ = promo_paga

    @property #hace que el método codigo_barras se comporte como un atributo de solo lectura. puedo acceder al valor del código de barras de un producto utilizando una sintaxis de atributo en lugar de una sintaxis de método.
    def codigo_de_barras(self):
        return self.__codigo_de_barras__
        
    def __str__(self): ##método str se utiliza para definir una representación en forma de cadena de un objeto cuando se llama a la función str() o cuando se imprime el objeto
        return f"{self.__codigo_de_barras__} - {self.__nombre__}  {self.__precio__}"


class ProductosComprados:
    def __init__(self,producto,cantidad):
        self.__producto__= producto
        self.__cantidad__= cantidad

    @property
    def cantidad_final_pagar(self):
        return (
            (self.__cantidad__ // self.__producto__.__promo_lleva__)
            * self.__producto__.__promo_paga__
        ) + self.__cantidad__ % self.__producto__.__promo_lleva__

    def calcular_total(self):
        return self.cantidad_final_pagar* self.__producto__.__precio__
    
    def __str__(self): #devuelve los productos con su cantidad y cuanto se debe pagar y calcula el total
        return (
            str(self.__producto__) +
            " x " + str(self.__cantidad__) +
            " (paga: " + str(self.cantidad_final_pagar) +
            ") -> " + str(self.calcular_total())
        )
    
class Compra:
    def __init__(self): #constructor de la clase compra
        self.__productos_comprados__= [] #los productos comprados son una lista

    def agregar_producto(self, producto_comprado): #funcion que agrega productos comprados a la lista de productos comprados
        self.__productos_comprados__.append(producto_comprado)

    @property 
    def total(self):
        precio_total = 0 #el precio total al iniciar la compra es cero
        for producto_comprado in self.__productos_comprados__: #recorre la lista de productos comprados // por cada elemento en la lista de productos comprados calcula el costo total del producto
            precio_producto_comprado = producto_comprado.calcular_total() #llama al metodo calcular_total()
            precio_total += precio_producto_comprado #suma el precio de cada producto comprado al precio total
        return precio_total #devuelve el precio total


    def __str__(self):
        return "\n".join([str(productos_comprados) for productos_comprados in self.__productos_comprados__ ])  

# Productos de la gondola

fideo=Producto('1092748108210','Fideos Matarazzo',1200)
yerba=Producto('4989999827188', 'Yerba Taragui', 2000)

# Compra

compra=Compra()

fideos_comprados=ProductosComprados(fideo,3)
yerba_comprada=ProductosComprados(yerba,2)

compra.agregar_producto(fideos_comprados)
compra.agregar_producto(yerba_comprada)

compra.total

# Ver si pueden implementar los descuentos por cantidad
