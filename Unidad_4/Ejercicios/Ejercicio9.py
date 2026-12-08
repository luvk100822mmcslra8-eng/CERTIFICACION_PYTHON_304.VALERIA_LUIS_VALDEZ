"""Calcular el area de un rectangulo"""
import unittest
def area_rectangulo(base,altura):
    return base * altura
class PruebaArea(unittest.TestCase):
    def test_area_rectangulo(self):
        self.assertEqual(area_rectangulo(5,3),10)
    def test_altura_cero(self):
        self.assertEqual(area_rectangulo(10,0),0)