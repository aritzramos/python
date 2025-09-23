class Calculadora:
    def __init__(self, numero1, numero2):
        self.numero1 = numero1
        self.numero2 = numero2
    
    def suma(self):
        return self.numero1 + self.numero2
    
    def resta(self):
        return self.numero1 - self.numero2
    
    def multiplicacion(self):
        return self.numero1 * self.numero2
    
    def division(self):
        if (self.numero2!=0):
            return self.numero1 / self.numero2
        else:
            return "No se puede dividir entre 0."
    
    
#numero1 = float(input("Introduce el numero 1: "))
#numero2 = float(input("Introduce el numero 2: "))
calculadora = Calculadora(5,2)

print(f"Suma: {calculadora.suma()}")
print(f"Resta: {calculadora.resta()}")
print(f"Multiplicación: {calculadora.multiplicacion()}")
print(f"División: {calculadora.division()}")