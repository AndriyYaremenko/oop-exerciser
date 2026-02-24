"""Tests for Exercise 36: Delegation Pattern"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises"))
from ex36_delegation import Logger, App


class TestLogger(unittest.TestCase):
    """Tests for the Logger class."""

    def test_logs_starts_empty(self):
        """Logger should initialise with an empty logs list."""
        logger = Logger()
        self.assertEqual(
            logger.logs, [],
            "Logger.logs should be an empty list after __init__"
        )

    def test_log_appends_message(self):
        """Logger.log() should append the message to the logs list."""
        logger = Logger()
        logger.log("hello")
        self.assertEqual(
            logger.logs, ["hello"],
            "log() should append the message to self.logs"
        )

    def test_log_multiple_messages(self):
        """Logger.log() should accumulate messages in order."""
        logger = Logger()
        logger.log("first")
        logger.log("second")
        self.assertEqual(
            logger.logs, ["first", "second"],
            "log() should append messages in the order they were logged"
        )

    def test_get_logs_returns_list(self):
        """get_logs() should return the internal logs list."""
        logger = Logger()
        logger.log("test")
        self.assertEqual(
            logger.get_logs(), ["test"],
            "get_logs() should return the same list as self.logs"
        )


class TestApp(unittest.TestCase):
    """Tests for the App class with delegation."""

    def test_do_something_returns_done(self):
        """do_something() should return the string 'Done'."""
        app = App(Logger())
        self.assertEqual(
            app.do_something(), "Done",
            "do_something() should return 'Done'"
        )

    def test_do_something_logs_action(self):
        """do_something() should log 'Action performed' via the logger."""
        logger = Logger()
        app = App(logger)
        app.do_something()
        self.assertIn(
            "Action performed", logger.logs,
            "do_something() should call logger.log('Action performed')"
        )

    def test_get_logs_delegates_to_logger(self):
        """App.get_logs() should delegate to logger.get_logs()."""
        logger = Logger()
        app = App(logger)
        app.do_something()
        self.assertEqual(
            app.get_logs(), logger.get_logs(),
            "App.get_logs() should delegate to self.logger.get_logs()"
        )

    def test_multiple_actions_logged(self):
        """Multiple do_something() calls should accumulate log entries."""
        app = App(Logger())
        app.do_something()
        app.do_something()
        self.assertEqual(
            len(app.get_logs()), 2,
            "Each do_something() call should add one log entry"
        )


if __name__ == "__main__":
    unittest.main()
