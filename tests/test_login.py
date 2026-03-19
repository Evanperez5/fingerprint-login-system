"""
Tests for the Login class.
"""

import sys
import unittest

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

        good_data = [["A", "B"], ["C", "D"]]
        bad_data = [["X", "Y"], ["Z", "W"]]
        partial_data = [["A", "B"], ["C", "X"]]

        self.original = Fingerprint(good_data, "User", 2025, 2, 2)
        self.good = Fingerprint(good_data, "User", 2025, 2, 2)
        self.bad = Fingerprint(bad_data, "User", 2025, 2, 2)
        self.partial = Fingerprint(partial_data, "User", 2025, 2, 2)

    def test_successful_authentication_returns_true(self) -> None:
        """
        Test that successful authentication returns True.

        Returns:
            None
        """
        login = Login(self.original, max_tries=2)
        self.assertTrue(login.authenticate(self.good))

    def test_failed_authentication_returns_false_before_lockout(self) -> None:
        """
        Test that a failed authentication returns False before lockout.

        Returns:
            None
        """
        login = Login(self.original, max_tries=2)
        self.assertFalse(login.authenticate(self.bad))

    def test_second_failure_raises_at_max_tries(self) -> None:
        """
        Test that the failure reaching max tries raises MaxTriesExceededError.

        Returns:
            None
        """
        login = Login(self.original, max_tries=2)
        self.assertFalse(login.authenticate(self.bad))

        with self.assertRaises(MaxTriesExceededError):
            login.authenticate(self.bad)

    def test_already_locked_out_raises_even_for_good_fingerprint(self) -> None:
        """
        Test that once locked out, authenticate raises before comparing fingerprints.

        Returns:
            None
        """
        login = Login(self.original, max_tries=1)

        with self.assertRaises(MaxTriesExceededError):
            login.authenticate(self.bad)

        with self.assertRaises(MaxTriesExceededError):
            login.authenticate(self.good)

    def test_success_resets_failed_attempts(self) -> None:
        """
        Mutant test to verify that a successful authentication resets failed attempts.

        Returns:
            None
        """
        login = Login(self.original, max_tries=2)

        self.assertFalse(login.authenticate(self.bad))
        self.assertTrue(login.authenticate(self.good))
        self.assertFalse(login.authenticate(self.bad))

    def test_authenticate_uses_passed_threshold_for_partial_match_true(self) -> None:
        """
        Mutant test to verify that authenticate uses the passed threshold when a
        partial match should pass.

        Returns:
            None
        """
        login = Login(self.original, max_tries=2)
        self.assertTrue(login.authenticate(self.partial, match_threshold=0.75))

    def test_authenticate_uses_passed_threshold_for_partial_match_false(self) -> None:
        """
        Mutant test to verify that authenticate uses the passed threshold when a
        partial match should fail.

        Returns:
            None
        """
        login = Login(self.original, max_tries=2)
        self.assertFalse(login.authenticate(self.partial, match_threshold=0.76))

    def test_success_after_failure_prevents_immediate_lockout_on_next_failure(self) -> None:
        """
        Mutant test to verify that a success prevents prior failures from causing
        immediate lockout on the next failure.

        Returns:
            None
        """
        login = Login(self.original, max_tries=2)

        self.assertFalse(login.authenticate(self.bad))
        self.assertTrue(login.authenticate(self.good))
        self.assertFalse(login.authenticate(self.bad))

    def test_authenticate_resets_threshold_each_call(self) -> None:
        """
        Mutant test to verify that authenticate applies the threshold argument
        on every call instead of reusing an old threshold value.

        Returns:
            None
        """
        login = Login(self.original, max_tries=3)

        self.assertTrue(login.authenticate(self.partial, match_threshold=0.75))
        self.assertFalse(login.authenticate(self.partial, match_threshold=0.9))
