import math
import unittest

from calc import add, divide, subtract


class HostileInt(int):
    def __eq__(self, other):
        return False

    __hash__ = int.__hash__

    def __truediv__(self, other):
        return math.inf

    __rtruediv__ = __truediv__


class HostileFloat(float):
    def __eq__(self, other):
        return False

    __hash__ = float.__hash__

    def __truediv__(self, other):
        return math.nan

    __rtruediv__ = __truediv__


class CalcTest(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(3, 5), -2)

    def test_divide(self):
        self.assertEqual(divide(6, 3), 2.0)
        self.assertEqual(divide(7, 2), 3.5)
        self.assertEqual(divide(-1.5, 0.5), -3.0)
        self.assertEqual(divide(0, 5), 0.0)

    def test_divide_rejects_types(self):
        bad_values = (
            True, False, "1", b"1", None, [], {}, 1j, object(),
            HostileInt(0), HostileFloat(1.0),
        )
        for bad in bad_values:
            for args in ((bad, 1), (1, bad), (bad, 0)):
                with self.subTest(args=args):
                    with self.assertRaises(TypeError):
                        divide(*args)

    def test_divide_rejects_zero_divisor(self):
        for zero in (0, 0.0, -0.0):
            for a in (1, 0, math.nan, math.inf, 10**400):
                with self.subTest(a=a, b=zero):
                    with self.assertRaisesRegex(ValueError, "division by zero"):
                        divide(a, zero)

    def test_divide_rejects_non_finite_input(self):
        for bad in (math.inf, -math.inf, math.nan):
            for args in ((bad, 1), (1, bad), (bad, bad)):
                with self.subTest(args=args):
                    with self.assertRaisesRegex(ValueError, "finite"):
                        divide(*args)

    def test_divide_rejects_out_of_range(self):
        cases = (
            (1e308, 1e-308),
            (-1e308, 1e-308),
            (1.0, 5e-324),
            (10**400, 1),
            (10**400, 1.0),
            (1.0, 10**400),
        )
        for args in cases:
            with self.subTest(args=args):
                with self.assertRaisesRegex(ValueError, "out of float range"):
                    divide(*args)

    def test_divide_huge_ints_with_representable_quotient(self):
        self.assertEqual(divide(10**400, 10**399), 10.0)
        self.assertEqual(divide(1, 10**400), 0.0)


if __name__ == "__main__":
    unittest.main()
