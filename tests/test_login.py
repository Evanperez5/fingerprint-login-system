"""
Tests for the Login class.
"""

import unittest
import sys

sys.path.append(".")
from src.fingerprint import Fingerprint
from src.login import Login, MaxTriesExceededError


class TestLogin(unittest.TestCase):
    """Test suite for the Login class."""

    def setUp(self) -> None:
        """
        Set up reusable login data for tests.

        Returns:
            None
        """
        Fingerprint.match_threshold = 0.9

        original_data = [["A", "B"], ["C", "D"]]
        bad_data = [["X", "Y"], ["Z", "W"]]

        self.original = Fingerprint(original_data, "User", 2025, 2, 2)
        self.good = Fingerprint(original_data, "User", 2025, 2, 2)
        self.bad = Fingerprint(bad_data, "User", 2025, 2, 2)
        self.partial = Fingerprint([["A", "B"], ["C", "X"]], "User", 2025, 2, 2)

        self.login = Login(self.original, max_tries=2)

    def test_successful_authentication_returns_true(self) -> None:
        """
        Test that successful authentication returns True.

        Returns:
            None
        """
        self.assertTrue(self.login.authenticate(self.good))

    def test_failed_authentication_returns_false(self) -> None:
        """
        Test that a failed authentication before lockout returns False.

        Returns:
            None
        """
        self.assertFalse(self.login.authenticate(self.bad))

    def test_authenticate_raises_after_reaching_max_tries(self) -> None:
        """
        Test that authentication raises MaxTriesExceededError after max tries.

        Returns:
            None
        """
        self.login.authenticate(self.bad)

        with self.assertRaises(MaxTriesExceededError):
            self.login.authenticate(self.bad)

    def test_authenticate_raises_when_already_locked_out(self) -> None:
        """
        Test that authentication raises MaxTriesExceededError when already locked out.

        Returns:
            None
        """
        self.login.authenticate(self.bad)

        with self.assertRaises(MaxTriesExceededError):
            self.login.authenticate(self.bad)

        with self.assertRaises(MaxTriesExceededError):
            self.login.authenticate(self.good)

    def test_success_resets_failed_attempts(self) -> None:
        """
        Mutant test to verify that a successful login resets failed attempts.

        Returns:
            None
        """
        self.assertFalse(self.login.authenticate(self.bad))
        self.assertTrue(self.login.authenticate(self.good))
        self.assertFalse(self.login.authenticate(self.bad))

    def test_authenticate_uses_given_threshold_boundary(self) -> None:
        """
        Mutant test to verify that authenticate uses the provided threshold exactly.

        Returns:
            None
        """
        self.assertTrue(self.login.authenticate(self.partial, match_threshold=0.75))

    def test_success_after_failure_does_not_lock_out_next_failure(self) -> None:
        """
        Mutant test to verify that a success prevents prior failures from causing
        immediate lockout.

        Returns:
            None
        """
        self.assertFalse(self.login.authenticate(self.bad))
        self.assertTrue(self.login.authenticate(self.good))
        self.assertFalse(self.login.authenticate(self.bad))

    def test_threshold_change_persists_for_current_authentication_call(self) -> None:
        """
        Mutant test to verify that the threshold passed into authenticate is applied
        before the equality check.

        Returns:
            None
        """
        self.assertFalse(self.login.authenticate(self.partial, match_threshold=0.76))
