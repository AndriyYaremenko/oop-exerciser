"""Tests for Exercise 15: Counting Instances with a Class Variable."""

import unittest

from ex15_counting_instances import Tracker


class TestCountingInstances(unittest.TestCase):
    """Tests that verify Tracker.count increments with each new instance."""

    def setUp(self):
        """Reset the counter before each test to ensure independence."""
        Tracker.count = 0

    def test_initial_count_is_zero(self):
        """Tracker.count should start at 0 before any instances are created."""
        self.assertEqual(
            Tracker.count,
            0,
            "Tracker.count should be 0 before any instances are created. "
            "Define it as a class variable set to 0.",
        )

    def test_one_instance_increments_count(self):
        """Creating one Tracker instance should set count to 1."""
        Tracker()
        self.assertEqual(
            Tracker.count,
            1,
            "After creating one Tracker(), Tracker.count should be 1. "
            "Use `Tracker.count += 1` in __init__.",
        )

    def test_three_instances_increment_count(self):
        """Creating three instances should set count to 3."""
        Tracker()
        Tracker()
        Tracker()
        self.assertEqual(
            Tracker.count,
            3,
            "After creating three Tracker instances, Tracker.count should be 3.",
        )

    def test_count_is_on_class(self):
        """count should be a class-level variable, not only on instances."""
        self.assertIn(
            "count",
            Tracker.__dict__,
            "count should be defined at the class level (not only inside __init__).",
        )

    def test_count_accessible_via_instance(self):
        """Instances should also be able to read the count."""
        t = Tracker()
        self.assertEqual(
            t.count,
            1,
            "An instance should be able to access Tracker.count through self.count.",
        )


if __name__ == "__main__":
    unittest.main()
