"""
Tests for the Login class.
"""

import unittest
import sys

sys.path.append(".")
from src.fingerprint import Fingerprint
from src.login import Login, MaxTriesExceededError


class TestLogin(unittest.TestCase):
    """Test suite for Login class."""

    def setUp(self) -> None:
        """
        Set up reusable login test data.

        Returns:
            None
        """
        data = [["A", "B"], ["C", "D"]]

        self.original = Fingerprint(data, "User", 2025, 2, 2)
        self.login = Login(self.original, max_tries=2)

        self.good = Fingerprint(data, "User", 2025, 2, 2)
        self.bad = Fingerprint([["X", "Y"], ["Z", "W"]], "User", 2025, 2, 2)

    def test_success(self) -> None:
        """
        Test successful authentication.

        Returns:
            None
        """
        self.assertTrue(self.login.authenticate(self.good))

    def test_failure(self) -> None:
        """
        Test failed authentication attempt.

        Returns:
            None
        """
        self.assertFalse(self.login.authenticate(self.bad))

    def test_lockout(self) -> None:
        """
        Test lockout after exceeding max attempts.

        Returns:
            None
        """
        self.login.authenticate(self.bad)

        with self.assertRaises(MaxTriesExceededError):
            self.login.authenticate(self.bad)

    def test_reset_after_success(self) -> None:
        """
        Mutant test: ensure failed attempts reset after success.

        Returns:
            None
        """
        self.login.authenticate(self.bad)
        self.assertTrue(self.login.authenticate(self.good))

    def test_threshold_used(self) -> None:
        """
        Mutant test: verify threshold is applied in authentication.

        Returns:
            None
        """
        partial = Fingerprint([["A", "B"], ["C", "X"]], "User", 2025, 2, 2)

        self.assertTrue(
            self.login.authenticate(partial, match_threshold=0.75)
        )
