import unittest
from mat_1 import somar
class test_mat(unittest.TestCase):
    def test_soma(self):
        resultado = somar(2,2)
        self.assertEqual(resultado-2,4)

if __name__ == "__main__":
    unittest.main()