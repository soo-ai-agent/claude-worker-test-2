import unittest

from calculator import multiply


class MultiplyTest(unittest.TestCase):
    def test_2와_3을_곱하면_6을_돌려준다(self):
        self.assertEqual(multiply(2, 3), 6)
