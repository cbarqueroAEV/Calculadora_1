import unittest
from Calculadora import Calculadora

class TestProducto(unittest.TestCase):

    def setUp(self):
        self.calc = Calculadora()

    def test_numero_positivo(self):
        self.assertEqual(self.calc.Potencia_n(5, 3 ), 125)

    def test_numero_negativo(self):
        self.assertEqual(self.calc.Potencia_n(-5, 3), -125)
    
    def test_numero_decimal(self):
        self.assertEqual(self.calc.Potencia_n(-1.5, 4), 5.0625)

    def test_numero_cero(self):
        self.assertEqual(self.calc.Potencia_n(10, 0), 1)

if __name__ == "__main__":
    unittest.main() 
