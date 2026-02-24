"""Tests for Exercise 44: Single Responsibility Principle"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "exercises"))
from ex44_single_responsibility import User, UserRepository, EmailService, create_user


class TestUser(unittest.TestCase):
    """Tests for the User data class."""

    def test_name_stored(self):
        """User should store the name attribute."""
        u = User("Alice", "a@b.com")
        self.assertEqual(u.name, "Alice", "User.name should be stored")

    def test_email_stored(self):
        """User should store the email attribute."""
        u = User("Alice", "a@b.com")
        self.assertEqual(u.email, "a@b.com", "User.email should be stored")


class TestUserRepository(unittest.TestCase):
    """Tests for the UserRepository class."""

    def test_starts_empty(self):
        """UserRepository should start with an empty users list."""
        repo = UserRepository()
        self.assertEqual(
            repo.users, [],
            "UserRepository.users should be empty after __init__"
        )

    def test_save_adds_user(self):
        """save() should add the user to the internal list."""
        repo = UserRepository()
        u = User("Alice", "a@b.com")
        repo.save(u)
        self.assertEqual(
            len(repo.users), 1,
            "save() should append the user to the users list"
        )

    def test_find_existing_user(self):
        """find() should return the user with the matching name."""
        repo = UserRepository()
        u = User("Alice", "a@b.com")
        repo.save(u)
        found = repo.find("Alice")
        self.assertIs(
            found, u,
            "find('Alice') should return the saved User instance"
        )

    def test_find_nonexistent_user(self):
        """find() should return None when no user matches."""
        repo = UserRepository()
        self.assertIsNone(
            repo.find("Ghost"),
            "find() should return None when the user is not found"
        )


class TestEmailService(unittest.TestCase):
    """Tests for the EmailService class."""

    def test_starts_empty(self):
        """EmailService should start with an empty sent list."""
        svc = EmailService()
        self.assertEqual(
            svc.sent, [],
            "EmailService.sent should be empty after __init__"
        )

    def test_send_welcome(self):
        """send_welcome() should add the welcome message to sent."""
        svc = EmailService()
        u = User("Alice", "a@b.com")
        result = svc.send_welcome(u)
        self.assertEqual(
            result, "Welcome Alice!",
            "send_welcome() should return 'Welcome {name}!'"
        )
        self.assertEqual(
            svc.sent, ["Welcome Alice!"],
            "send_welcome() should append the message to the sent list"
        )


class TestCreateUser(unittest.TestCase):
    """Tests for the create_user orchestration function."""

    def test_creates_and_returns_user(self):
        """create_user() should return a User with the given name and email."""
        repo = UserRepository()
        email_svc = EmailService()
        user = create_user("Alice", "a@b.com", repo, email_svc)
        self.assertIsInstance(user, User, "create_user() should return a User")
        self.assertEqual(user.name, "Alice", "Returned user should have the given name")

    def test_saves_to_repo(self):
        """create_user() should save the user in the repository."""
        repo = UserRepository()
        email_svc = EmailService()
        create_user("Alice", "a@b.com", repo, email_svc)
        self.assertIsNotNone(
            repo.find("Alice"),
            "The user should be findable in the repository after creation"
        )

    def test_sends_welcome_email(self):
        """create_user() should send a welcome email."""
        repo = UserRepository()
        email_svc = EmailService()
        create_user("Alice", "a@b.com", repo, email_svc)
        self.assertEqual(
            email_svc.sent, ["Welcome Alice!"],
            "create_user() should trigger a welcome email via EmailService"
        )


if __name__ == "__main__":
    unittest.main()
