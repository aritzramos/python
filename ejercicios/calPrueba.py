import unittest

from calculadora import Calculadora

class TestCalculadora(unittest.TestCase):
    
    def setUp(self):
        print("Empezamos la prueba")
        self.calculadora = Calculadora(8,2)
    
    def test_suma(self):
        print("prueba de suma correcta:")
        self.assertEqual(self.calculadora.suma(), 10, "La suma es incorrecta")
    
    def test_suma_erronea(self):
        print("prueba de suma erronea:")
        self.assertNotEqual(self.calculadora.suma(), 11, "La suma es incorrecta")
        
    def test_resta(self):
        print("prueba de resta correcta:")
        self.assertEqual(self.calculadora.resta(), 6, "La resta es correcta")
    
    def test_resta_erronea(self):
        print("prueba de resta erronea:")
        self.assertNotEqual(self.calculadora.resta(), 11, "La resta es incorrecta")
    
    def test_multiplicacion(self):
        print("prueba de multiplicación correcta:")
        self.assertEqual(self.calculadora.multiplicacion(), 16, "La multiplicación es correcta")
    
    def test_multiplicacion_erronea(self):
        print("prueba de multiplicacion erronea:")
        self.assertNotEqual(self.calculadora.multiplicacion(), 11, "La multiplicacion es incorrecta")
    
    def test_division(self):
        print("prueba de division correcta:")
        self.assertEqual(self.calculadora.division(), 4, "La division es correcta")
    
    def test_division_erronea(self):
        print("prueba de division erronea:")
        self.assertNotEqual(self.calculadora.division(), 11, "La division es incorrecta")
    
    def tearDown(self):
        print("Terminamos prueba")
if __name__ == '__main__':
    unittest.main()