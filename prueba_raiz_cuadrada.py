import unittest
from Calculadora import Calculadora

class TestProducto(unittest.TestCase):

    def setUp(self):
        self.calc = Calculadora()

    def test_numero_positivo(self):
        self.assertEqual(self.calc.Raiz_cuadrada(25), 5)

    def test_error_numero_negativo(self):
        with self.assertRaises(ValueError):
            self.calc.Raiz_cuadrada(-9)
            
    def test_numero_decimal(self):
        self.assertEqual(self.calc.Raiz_cuadrada(1.44), 1.2)

    def test_numero_cero(self):
        self.assertEqual(self.calc.Raiz_cuadrada(0), 0)

if __name__ == "__main__":
    unittest.main()
