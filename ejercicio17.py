class FiguraGeometrica:
    def __init__(self, ancho, altura):
        self.ancho = ancho
        self.altura = altura
    
    def area(self):
        pass
    
class Rectangulo(FiguraGeometrica):
    
    def __init__(self, ancho, altura):
        super().__init__(ancho, altura)
    def area(self):
        return self.ancho * self.altura

class Triangulo(FiguraGeometrica):
    
    def __init__(self, ancho, altura):
        super().__init__(ancho, altura)
    def area(self):
        return self.ancho * self.altura/2
        


rectangulo1 = Rectangulo(10,10)
print(rectangulo1.area())
triangulo = Triangulo(10,10)
print(triangulo.area())