import unittest

from calculator import multiply, power, subtract


class MultiplyTest(unittest.TestCase):
    def test_2와_3을_곱하면_6을_돌려준다(self):
        self.assertEqual(multiply(2, 3), 6)


class SubtractTest(unittest.TestCase):
    def test_5에서_3을_빼면_2를_돌려준다(self):
        self.assertEqual(subtract(5, 3), 2)


class PowerTest(unittest.TestCase):
    def test_2의_3제곱은_8을_돌려준다(self):
        self.assertEqual(power(2, 3), 8)

    def test_지수가_0이면_1을_돌려준다(self):
        self.assertEqual(power(5, 0), 1)
