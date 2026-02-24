"""Tests for Exercise 46: Liskov Substitution Principle"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises"))
from ex46_liskov_substitution import Bird, FlyingBird, Penguin, move_all


class TestBirdHierarchy(unittest.TestCase):
    """Tests for the LSP-compliant Bird hierarchy."""

    def test_flying_bird_move(self):
        """FlyingBird.move() should return 'Flying'."""
        bird = FlyingBird()
        self.assertEqual(
            bird.move(), "Flying",
            "FlyingBird.move() should return 'Flying'"
        )

    def test_penguin_move(self):
        """Penguin.move() should return 'Swimming'."""
        bird = Penguin()
        self.assertEqual(
            bird.move(), "Swimming",
            "Penguin.move() should return 'Swimming'"
        )

    def test_flying_bird_is_bird(self):
        """FlyingBird should be a subclass of Bird."""
        self.assertTrue(
            issubclass(FlyingBird, Bird),
            "FlyingBird should inherit from Bird"
        )

    def test_penguin_is_bird(self):
        """Penguin should be a subclass of Bird."""
        self.assertTrue(
            issubclass(Penguin, Bird),
            "Penguin should inherit from Bird"
        )

    def test_penguin_does_not_raise(self):
        """Penguin.move() should NOT raise an exception (LSP compliance)."""
        bird = Penguin()
        try:
            result = bird.move()
        except Exception:
            self.fail(
                "Penguin.move() should not raise an exception — "
                "this violates the Liskov Substitution Principle"
            )
        self.assertIsNotNone(result, "Penguin.move() should return a value")


class TestMoveAll(unittest.TestCase):
    """Tests for the move_all function."""

    def test_mixed_birds(self):
        """move_all() should work with any mix of Bird subclasses."""
        birds = [FlyingBird(), Penguin()]
        result = move_all(birds)
        self.assertEqual(
            result, ["Flying", "Swimming"],
            "move_all() should return a list of move() results"
        )

    def test_empty_list(self):
        """move_all() with an empty list should return an empty list."""
        self.assertEqual(
            move_all([]), [],
            "move_all([]) should return []"
        )

    def test_all_flying(self):
        """move_all() should handle a list of only FlyingBirds."""
        birds = [FlyingBird(), FlyingBird()]
        result = move_all(birds)
        self.assertEqual(
            result, ["Flying", "Flying"],
            "move_all() with only FlyingBirds should return all 'Flying'"
        )

    def test_all_penguins(self):
        """move_all() should handle a list of only Penguins."""
        birds = [Penguin(), Penguin()]
        result = move_all(birds)
        self.assertEqual(
            result, ["Swimming", "Swimming"],
            "move_all() with only Penguins should return all 'Swimming'"
        )


if __name__ == "__main__":
    unittest.main()
