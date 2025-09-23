class animal():
    
    def __init__(self, nombre = ""):
        
        self.nombre=nombre
        
    def mostrarNombre(self):
        print(self.nombre)
    
    def __str__(self):
        return "Nombre: " + self.nombre
class perro(animal):
    
    def __init__(self):
        super().__init__("Perro")
            
class gato(animal):
    def __init__(self):
        self.nombre = "Gato"

animal1 = perro()
animal2 = gato()
animal3 = animal("Cerdo")

#animal1.mostrarNombre()
#animal2.mostrarNombre()
#animal3.mostrarNombre()