import unittest

from src.even_fibonacci import sum_even_fibonacci


class SumEvenFibonacciTests(unittest.TestCase):
    def test_returns_zero_when_limit_is_zero(self) -> None:
        self.assertEqual(sum_even_fibonacci(0), 0)

    def test_sums_even_values_up_to_small_limit(self) -> None:
        self.assertEqual(sum_even_fibonacci(10), 10)

    def test_returns_project_euler_answer(self) -> None:
        self.assertEqual(sum_even_fibonacci(4_000_000), 4_613_732)

    def test_rejects_negative_limit(self) -> None:
        with self.assertRaises(ValueError):
            sum_even_fibonacci(-1)


if __name__ == "__main__":
    unittest.main()
