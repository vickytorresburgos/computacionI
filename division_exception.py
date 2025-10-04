class DivisionPorCeroException(Exception):
    pass 

def __init__(self,message):
    self.__message__ = message

def __str__(self,message):
    return f"{self.message}"

def ingreseDividendo():
    while True:
        try:
            return float(input('Ingrese el dividendo: '))
        except ValueError:
                print('El dividendo debe ser un numero')

def ingreseDivisor():        
    while True:
        try:
            divisor = float(input('Ingrese divisor: '))
            if divisor == 0:
                raise DivisionPorCeroException('El divisor no puede ser igual a cero')
            return divisor
        except ValueError:
            print('El divisor debe ser un numero')
        except DivisionPorCeroException as e:
            print(e)

dividendo = ingreseDividendo()
divisor = ingreseDivisor()
resultado = dividendo / divisor
# print(f'El resultado de la division es: {resultado}')
print(resultado)