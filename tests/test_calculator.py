import contextlib
import io
import unittest
from unittest.mock import patch

import calculator


class CalculatorTests(unittest.TestCase):
    def run_calculator(self, *inputs):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(inputs)):
            with contextlib.redirect_stdout(output):
                calculator.main()
        return output.getvalue()

    def test_operations(self):
        for values, expected in (
            (("+", "2", "3"), "5.0"),
            (("-", "2", "3"), "-1.0"),
            (("*", "2", "3"), "6.0"),
            (("/", "7", "2"), "3.5"),
            (("^", "2", "3"), "8.0"),
            (("%", "7", "2"), "1.0"),
            (("//", "7", "2"), "3.0"),
            (("sqrt", "9"), "3.0"),
        ):
            with self.subTest(values=values):
                self.assertIn("Answer: " + expected, self.run_calculator(*values))

    def test_zero_divisors(self):
        for operator in ("/", "%", "//"):
            with self.subTest(operator=operator):
                self.assertIn("not possible to divide by zero", self.run_calculator(operator, "4", "0"))

    def test_bad_input(self):
        self.assertIn("Invalid numeric input.", self.run_calculator("+", "not-a-number"))
        self.assertIn("Unknown operation.", self.run_calculator("unknown"))
        self.assertIn("negative number", self.run_calculator("sqrt", "-4"))

    def test_arithmetic_overflow(self):
        self.assertIn("cannot be performed", self.run_calculator("^", "1e300", "20"))


if __name__ == "__main__":
    unittest.main()
