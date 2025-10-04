class Persona:
    def __init__ (self, nombre, mail): #self = referencia propia del objeto
        self.nombre = nombre #todos los atributos que estan en la clase padre estan en la clase hija
        self.mail = mail

class Alumno(Persona):
    def __init__ (self, nombre_alumno, mail):
        super().__init__(nombre_alumno,mail)
        self.inasistencias = 0
        self.dieta = ""

