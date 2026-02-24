"""Tests for Exercise 10: Default Parameter Values in __init__."""

import unittest

from ex10_init_defaults import Connection


class TestInitDefaults(unittest.TestCase):
    """Tests that verify Connection uses default values correctly."""

    def test_host_is_stored(self):
        """Connection('localhost').host should be 'localhost'."""
        c = Connection("localhost")
        self.assertEqual(
            c.host,
            "localhost",
            "host should be stored as self.host.",
        )

    def test_default_port(self):
        """Port should default to 8080 when not provided."""
        c = Connection("localhost")
        self.assertEqual(
            c.port,
            8080,
            "port should default to 8080. Use `port=8080` in the parameter list.",
        )

    def test_default_secure(self):
        """secure should default to False when not provided."""
        c = Connection("localhost")
        self.assertIs(
            c.secure,
            False,
            "secure should default to False. Use `secure=False` in the parameter list.",
        )

    def test_explicit_port(self):
        """An explicit port value should override the default."""
        c = Connection("example.com", port=443)
        self.assertEqual(
            c.port,
            443,
            "When port=443 is passed, self.port should be 443.",
        )

    def test_explicit_secure(self):
        """An explicit secure value should override the default."""
        c = Connection("example.com", port=443, secure=True)
        self.assertIs(
            c.secure,
            True,
            "When secure=True is passed, self.secure should be True.",
        )

    def test_all_explicit(self):
        """All three values should be stored when explicitly provided."""
        c = Connection("10.0.0.1", 3000, True)
        self.assertEqual(c.host, "10.0.0.1")
        self.assertEqual(c.port, 3000)
        self.assertIs(c.secure, True)


if __name__ == "__main__":
    unittest.main()
