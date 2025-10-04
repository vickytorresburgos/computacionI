class ValidationError(Exception):
    pass

class ValorNoEsNumero(Exception):
    pass

def validar(valor):
    if valor < 0 or valor > 10:
        raise ValidationError('El numero debe estar entre 0 y 10')  #error de negocio
    
def main():
    while True:
        ingreso = input('ingrese un numero del 0 al 10: ')  #try, except errores de python
        
        try:
            valor = int(ingreso)
            validar(valor)
            print(valor *10)
        
        except ValidationError as e: #error de negocio, se define como excepcion
            print('no es un numero del 0 al 10')
        
        except ValorNoEsNumero as e: #error de python, no se define como excepcion
            print('no es un numero')
        
        except Exception as e:
            print('paso algo')


