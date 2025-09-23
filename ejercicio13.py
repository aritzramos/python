class Estudiante:
    
    def __init__(self, nombre, edad, curso):
        self.nombre = nombre
        self.edad = edad
        self.curso = curso
        
    def mostrarDatos(self):
        print("Nombre: ", self.nombre,", Edad: ", self.edad,", Curso: ", self.curso)
    

estudiante1 = Estudiante("Carlos", "2ºDAW", 34)
estudiante2 = Estudiante("Alberto", "1ºDAW", 27)

estudiante1.mostrarDatos()
estudiante2.mostrarDatos()