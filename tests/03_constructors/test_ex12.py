"""Tests for Exercise 12: Alternative Constructor with @classmethod."""

import unittest

from ex12_from_string import Date


class TestFromString(unittest.TestCase):
    """Tests that verify Date.__init__ and Date.from_string."""

    def test_init_stores_year(self):
        """Date(2024, 1, 15).year should be 2024."""
        d = Date(2024, 1, 15)
        self.assertEqual(
            d.year,
            2024,
            "Date(2024, 1, 15).year should be 2024. Store self.year = year.",
        )

    def test_init_stores_month(self):
        """Date(2024, 1, 15).month should be 1."""
        d = Date(2024, 1, 15)
        self.assertEqual(
            d.month,
            1,
            "Date(2024, 1, 15).month should be 1.",
        )

    def test_init_stores_day(self):
        """Date(2024, 1, 15).day should be 15."""
        d = Date(2024, 1, 15)
        self.assertEqual(
            d.day,
            15,
            "Date(2024, 1, 15).day should be 15.",
        )

    def test_from_string_is_classmethod(self):
        """from_string should be a classmethod."""
        self.assertTrue(
            isinstance(Date.__dict__["from_string"], classmethod),
            "from_string should be decorated with @classmethod.",
        )

    def test_from_string_parses_year(self):
        """Date.from_string('2024-01-15').year should be 2024."""
        d = Date.from_string("2024-01-15")
        self.assertEqual(
            d.year,
            2024,
            "from_string should parse the year as an integer. Got: "
            f"{d.year!r}",
        )

    def test_from_string_parses_month(self):
        """Date.from_string('2024-01-15').month should be 1 (not '01')."""
        d = Date.from_string("2024-01-15")
        self.assertEqual(
            d.month,
            1,
            "from_string should parse the month as an integer. "
            "int('01') gives 1, not '01'.",
        )

    def test_from_string_parses_day(self):
        """Date.from_string('2024-01-15').day should be 15."""
        d = Date.from_string("2024-01-15")
        self.assertEqual(
            d.day,
            15,
            "from_string should parse the day as an integer.",
        )

    def test_from_string_returns_date_instance(self):
        """from_string should return an instance of Date."""
        d = Date.from_string("2000-06-30")
        self.assertIsInstance(
            d,
            Date,
            "from_string should return a Date instance. Use `cls(year, month, day)`.",
        )

    def test_from_string_different_date(self):
        """from_string should work with any valid YYYY-MM-DD string."""
        d = Date.from_string("1999-12-31")
        self.assertEqual(d.year, 1999)
        self.assertEqual(d.month, 12)
        self.assertEqual(d.day, 31)


if __name__ == "__main__":
    unittest.main()
