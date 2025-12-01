import unittest

from day1 import day1


INPUT: str = """L68
L30
R48
L5
R60
L55
L1
L99
R14
L82"""


class TestDay1(unittest.TestCase):
    def test_a(self):
        expected: int = 3
        self.assertEqual(day1.a(INPUT), expected)
