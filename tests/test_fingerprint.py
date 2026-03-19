"""
Tests for the Fingerprint class.
"""

import os
import sys
import tempfile
import unittest

sys.path.append(".")
from src.fingerprint import Fingerprint


class TestFingerprint(unittest.TestCase):  # pylint: disable=too-many-instance-attributes
    """Test suite for the Fingerprint class."""

    def setUp(self) -> None:
        """
        Set up reusable fingerprint data for tests.

        Returns:
            None
        """
        Fingerprint.match_threshold = 0.9

        self.base_data = [["A", "B"], ["C", "D"]]
        self.same_data = [["A", "B"], ["C", "D"]]
        self.diff_data = [["X", "Y"], ["Z", "W"]]
        self.partial_data = [["A", "B"], ["C", "X"]]

        self.base_fp = Fingerprint(self.base_data, "Test", 2025, 2, 2)
        self.same_fp = Fingerprint(self.same_data, "Test", 2025, 2, 2)
        self.diff_fp = Fingerprint(self.diff_data, "Test", 2025, 2, 2)
        self.partial_fp = Fingerprint(self.partial_data, "Test", 2025, 2, 2)

    def test_str(self) -> None:
        """
        Test the string representation of a fingerprint.

        Returns:
            None
        """
        self.assertEqual(
            str(self.base_fp),
            "Fingerprint for: Test. Year recorded: 2025"
        )

    def test_rows_property(self) -> None:
        """
        Test that the rows property returns the correct value.

        Returns:
            None
        """
        self.assertEqual(self.base_fp.rows, 2)

    def test_cols_property(self) -> None:
        """
        Test that the cols property returns the correct value.

        Returns:
            None
        """
        self.assertEqual(self.base_fp.cols, 2)

    def test_name_property(self) -> None:
        """
        Test that the name property returns the correct value.

        Returns:
            None
        """
        self.assertEqual(self.base_fp.name, "Test")

    def test_year_property(self) -> None:
        """
        Test that the year property returns the correct value.

        Returns:
            None
        """
        self.assertEqual(self.base_fp.year, 2025)

    def test_equal_true_for_identical_fingerprints(self) -> None:
        """
        Test equality for identical fingerprints.

        Returns:
            None
        """
        self.assertTrue(self.base_fp == self.same_fp)

    def test_equal_false_for_different_fingerprints(self) -> None:
        """
        Test inequality for completely different fingerprints.

        Returns:
            None
        """
        self.assertFalse(self.base_fp == self.diff_fp)

    def test_equal_false_for_non_fingerprint(self) -> None:
        """
        Test comparison with a non-Fingerprint object.

        Returns:
            None
        """
        self.assertFalse(self.base_fp == 17)

    def test_equal_false_for_dimension_mismatch(self) -> None:
        """
        Test inequality when fingerprint dimensions differ.

        Returns:
            None
        """
        different_fp = Fingerprint([["A", "B", "C", "D"]], "Test", 2025, 1, 4)
        self.assertFalse(self.base_fp == different_fp)

    def test_from_file_reads_correct_metadata_and_pixels(self) -> None:
        """
        Test that from_file reads a fingerprint file correctly.

        Returns:
            None
        """
        contents = "\n".join([
            "Mini",
            "2025",
            "2",
            "2",
            "AB   ",
            "CD   "
        ])

        with tempfile.NamedTemporaryFile(
            "w",
            delete=False,
            encoding="utf-8"
        ) as temp_file:
            temp_file.write(contents)
            temp_name = temp_file.name

        try:
            loaded = Fingerprint.from_file(temp_name)

            self.assertEqual(loaded.name, "Mini")
            self.assertEqual(loaded.year, 2025)
            self.assertEqual(loaded.rows, 2)
            self.assertEqual(loaded.cols, 2)

            expected = Fingerprint([["A", "B"], ["C", "D"]], "Mini", 2025, 2, 2)
            self.assertTrue(loaded == expected)
        finally:
            os.remove(temp_name)

    def test_threshold_exact_boundary_returns_true(self) -> None:
        """
        Mutant test to verify that equality returns True when accuracy equals
        the threshold exactly.

        Returns:
            None
        """
        Fingerprint.match_threshold = 0.75
        self.assertTrue(self.base_fp == self.partial_fp)

    def test_threshold_above_boundary_returns_false(self) -> None:
        """
        Mutant test to verify that equality returns False when threshold is
        slightly above the match accuracy.

        Returns:
            None
        """
        Fingerprint.match_threshold = 0.76
        self.assertFalse(self.base_fp == self.partial_fp)

    def test_equal_ignores_name_and_year(self) -> None:
        """
        Mutant test to verify that fingerprint equality depends on dimensions
        and pixel matches, not on name or year metadata.

        Returns:
            None
        """
        Fingerprint.match_threshold = 0.9

        different_metadata_fp = Fingerprint(
            [["A", "B"], ["C", "D"]],
            "DifferentName",
            1999,
            2,
            2
        )

        self.assertTrue(self.base_fp == different_metadata_fp)

    def test_equal_false_when_rows_match_but_cols_differ(self) -> None:
        """
        Mutant test to verify that equality returns False when the number of rows
        matches but the number of columns differs.

        Returns:
            None
        """
        same_rows_diff_cols = Fingerprint(
            [["A", "B", "X"], ["C", "D", "Y"]],
            "Test",
            2025,
            2,
            3
        )

        self.assertFalse(self.base_fp == same_rows_diff_cols)

    def test_equal_false_when_cols_match_but_rows_differ(self) -> None:
        """
        Mutant test to verify that equality returns False when the number of columns
        matches but the number of rows differs.

        Returns:
            None
        """
        same_cols_diff_rows = Fingerprint(
            [["A", "B"], ["C", "D"], ["X", "Y"]],
            "Test",
            2025,
            3,
            2
        )

        self.assertFalse(self.base_fp == same_cols_diff_rows)
