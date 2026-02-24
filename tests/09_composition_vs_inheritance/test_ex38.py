"""Tests for Exercise 38: Dependency Injection"""
import sys
import os
import unittest
from abc import ABC

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises"))
from ex38_dependency_injection import (
    NotificationService, EmailService, SMSService, OrderProcessor
)


class TestNotificationService(unittest.TestCase):
    """Tests for the abstract NotificationService."""

    def test_is_abstract(self):
        """NotificationService should be an abstract base class."""
        self.assertTrue(
            issubclass(NotificationService, ABC),
            "NotificationService should inherit from ABC"
        )

    def test_cannot_instantiate(self):
        """NotificationService should not be directly instantiable."""
        with self.assertRaises(TypeError,
                               msg="Instantiating an abstract class should raise TypeError"):
            NotificationService()


class TestEmailService(unittest.TestCase):
    """Tests for the EmailService implementation."""

    def test_send_returns_email_format(self):
        """EmailService.send() should return 'Email: {message}'."""
        svc = EmailService()
        self.assertEqual(
            svc.send("hello"), "Email: hello",
            "EmailService.send() should return 'Email: {message}'"
        )

    def test_is_notification_service(self):
        """EmailService should be a subclass of NotificationService."""
        self.assertTrue(
            issubclass(EmailService, NotificationService),
            "EmailService should inherit from NotificationService"
        )


class TestSMSService(unittest.TestCase):
    """Tests for the SMSService implementation."""

    def test_send_returns_sms_format(self):
        """SMSService.send() should return 'SMS: {message}'."""
        svc = SMSService()
        self.assertEqual(
            svc.send("hello"), "SMS: hello",
            "SMSService.send() should return 'SMS: {message}'"
        )

    def test_is_notification_service(self):
        """SMSService should be a subclass of NotificationService."""
        self.assertTrue(
            issubclass(SMSService, NotificationService),
            "SMSService should inherit from NotificationService"
        )


class TestOrderProcessor(unittest.TestCase):
    """Tests for the OrderProcessor with dependency injection."""

    def test_process_with_email(self):
        """process_order() should use EmailService when injected."""
        processor = OrderProcessor(EmailService())
        self.assertEqual(
            processor.process_order(42), "Email: Order 42 processed",
            "process_order() should delegate to the injected notifier"
        )

    def test_process_with_sms(self):
        """process_order() should use SMSService when injected."""
        processor = OrderProcessor(SMSService())
        self.assertEqual(
            processor.process_order(7), "SMS: Order 7 processed",
            "process_order() should delegate to the injected notifier"
        )

    def test_process_different_order_id(self):
        """process_order() should include the order_id in the message."""
        processor = OrderProcessor(EmailService())
        self.assertEqual(
            processor.process_order(100), "Email: Order 100 processed",
            "process_order() should format the order_id into the message"
        )


if __name__ == "__main__":
    unittest.main()
