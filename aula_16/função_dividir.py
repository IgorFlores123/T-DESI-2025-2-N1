import unittest
from mat_1 import dividir
def dividir(x, y):
    return x/y
class TestDividir(unittest.TestCase):
    
    def test_divisao_por_zero(self):
        with self.assertRaises(ZeroDivisionError):
            dividir(10, 0)

if __name__ == "__main__":
    unittest.main()