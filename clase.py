class animal():
    
    def __init__(self, nombre = ""):
        
        self.nombre=nombre
        
    def mostrarNombre(self):
        print(self.nombre)
    
    def __str__(self):
       return self.nombre
        
              
animal1 = animal("Perro")
animal2 = animal("Gato")

animal1.mostrarNombre()
animal2.mostrarNombre()
print(animal1)
print(animal2)