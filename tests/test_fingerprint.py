"""
Tests for the Fingerprint class.
"""

import unittest
import sys

sys.path.append(".")
from src.fingerprint import Fingerprint


class TestFingerprint(unittest.TestCase):
    """Test suite for Fingerprint class."""

    def setUp(self) -> None:
        """
        Set up reusable fingerprint data for tests.

        Returns:
            None
        """
        Fingerprint.match_threshold = 0.9

        self.data1 = [["A", "B"], ["C", "D"]]
        self.data2 = [["A", "B"], ["C", "D"]]
        self.data3 = [["X", "Y"], ["Z", "W"]]

        self.fp1 = Fingerprint(self.data1, "Test", 2025, 2, 2)
        self.fp2 = Fingerprint(self.data2, "Test", 2025, 2, 2)
        self.fp3 = Fingerprint(self.data3, "Test", 2025, 2, 2)

    def test_str(self) -> None:
        """
        Test string representation of fingerprint.

        Returns:
            None
        """
        self.assertEqual(
            str(self.fp1),
            "Fingerprint for: Test. Year recorded: 2025"
        )

    def test_equal_true(self) -> None:
        """
        Test equality for identical fingerprints.

        Returns:
            None
        """
        self.assertTrue(self.fp1 == self.fp2)

    def test_equal_false(self) -> None:
        """
        Test inequality for completely different fingerprints.

        Returns:
            None
        """
        self.assertFalse(self.fp1 == self.fp3)

    def test_not_fingerprint(self) -> None:
        """
        Test comparison with non-Fingerprint object.

        Returns:
            None
        """
        self.assertFalse(self.fp1 == 123)

    def test_dimension_mismatch(self) -> None:
        """
        Test inequality when dimensions differ.

        Returns:
            None
        """
        fp_diff = Fingerprint([["A"]], "Test", 2025, 1, 1)
        self.assertFalse(self.fp1 == fp_diff)

    def test_threshold_effect(self) -> None:
        """
        Mutant test: ensure threshold affects equality result.

        Returns:
            None
        """
        Fingerprint.match_threshold = 1.0
        self.assertFalse(self.fp1 == self.fp3)

    def test_partial_match(self) -> None:
        """
        Mutant test: verify partial match passes at lower threshold.

        Returns:
            None
        """
        data_partial = [["A", "B"], ["C", "X"]]
        fp_partial = Fingerprint(data_partial, "Test", 2025, 2, 2)

        Fingerprint.match_threshold = 0.75
        self.assertTrue(self.fp1 == fp_partial)
