import unittest
from Calculadora import Calculadora

class TestProducto(unittest.TestCase):

    def setUp(self):
        self.calc = Calculadora()

    def test_numero_positivo(self):
        self.assertEqual(self.calc.Potencia_2(5), 25)

    def test_numero_negativo(self):
        self.assertEqual(self.calc.Potencia_2(-5), 25)
    
    def test_numero_decimal(self):
        self.assertEqual(self.calc.Potencia_2(-10.5), 110.25)

    def test_numero_cero(self):
        self.assertEqual(self.calc.Potencia_2(0), 0)

if __name__ == "__main__":
    unittest.main() 
