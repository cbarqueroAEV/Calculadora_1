import unittest
from Calculadora import Calculadora

class TestSuma(unittest.TestCase):

    def setUp(self):
        self.calc = Calculadora()

    def test_numero_positivo(self):
        self.assertEqual(self.calc.Suma(4, 5), 9)

    def test_numero_negativo(self):
        self.assertEqual(self.calc.Suma(-5, -5), -10)
    
    def test_numero_decimal(self):
        self.assertEqual(self.calc.Suma(-5.5, 5), -0.5)

    def test_numero_cero(self):
        self.assertEqual(self.calc.Suma(0, 0), 0)

if __name__ == "__main__":
    unittest.main()
