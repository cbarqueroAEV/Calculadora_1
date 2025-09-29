import unittest
from Calculadora import Calculadora

class TestProducto(unittest.TestCase):

    def setUp(self):
        self.calc = Calculadora()

    def test_numero_positivo(self):
        self.assertEqual(self.calc.Producto(6, 5), 30)

    def test_numero_negativo(self):
        self.assertEqual(self.calc.Producto(-5, -5), 25)
    
    def test_numero_decimal(self):
        self.assertEqual(self.calc.Producto(-5.5, 5), -27.5)

    def test_numero_cero(self):
        self.assertEqual(self.calc.Producto(0, 0), 0)

if __name__ == "__main__":
    unittest.main()
