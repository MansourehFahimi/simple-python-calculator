import unittest

from arithmetic import evaluate_expression


class ArithmeticTests(unittest.TestCase):
    def test_basic_operations(self):
        for expression, expected in (
            ("2 + 3 * 4", 14),
            ("(2 + 3) * 4", 20),
            ("-3 + +2", -1),
            ("7 / 2", 3.5),
            ("7 // 2", 3),
            ("7 % 2", 1),
            ("2 ** 8", 256),
            (" 0.5 + 1.25 ", 1.75),
        ):
            with self.subTest(expression=expression):
                self.assertEqual(evaluate_expression(expression), expected)

    def test_rejects_non_arithmetic(self):
        for expression in (
            "abs(-1)", "x", "True", "'hello'", "[1, 2]", "(1).__class__",
            "1 == 1", "1 | 2", "2j",
        ):
            with self.subTest(expression=expression):
                with self.assertRaises(ValueError):
                    evaluate_expression(expression)

    def test_rejects_invalid_or_unbounded_input(self):
        for expression in ("", "1e999", "2 ** 1000", "9" * 257, "(-1) ** 0.5"):
            with self.subTest(expression=expression):
                with self.assertRaises(ValueError):
                    evaluate_expression(expression)

    def test_arithmetic_and_syntax_errors(self):
        with self.assertRaises(ZeroDivisionError):
            evaluate_expression("1 / 0")
        with self.assertRaises(SyntaxError):
            evaluate_expression("1+")


if __name__ == "__main__":
    unittest.main()
