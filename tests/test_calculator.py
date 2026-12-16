import unittest

from calculator import multiply, subtract


class MultiplyTest(unittest.TestCase):
    def test_2와_3을_곱하면_6을_돌려준다(self):
        self.assertEqual(multiply(2, 3), 6)


class SubtractTest(unittest.TestCase):
    def test_5에서_3을_빼면_2를_돌려준다(self):
        self.assertEqual(subtract(5, 3), 2)
