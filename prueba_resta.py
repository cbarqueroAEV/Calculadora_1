import unittest
from Calculadora import Calculadora

class TestResta(unittest.TestCase):

    def setUp(self):
        self.calc = Calculadora()

    def test_numero_positivo(self):
        self.assertEqual(self.calc.Resta(6, 5), 1)

    def test_numero_negativo(self):
        self.assertEqual(self.calc.Resta(-5, -5), 0)
    
    def test_numero_decimal(self):
        self.assertEqual(self.calc.Resta(-5.5, 5), -10.5)

    def test_numero_cero(self):
        self.assertEqual(self.calc.Resta(0, 0), 0)

if __name__ == "__main__":
    unittest.main()
