"""
Tests for the Fingerprint class.
"""

import os
import tempfile
import unittest
import sys

sys.path.append(".")
from src.fingerprint import Fingerprint


class TestFingerprint(unittest.TestCase):
    """Test suite for the Fingerprint class."""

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
        Test the string representation of a fingerprint.

        Returns:
            None
        """
        self.assertEqual(
            str(self.fp1),
            "Fingerprint for: Test. Year recorded: 2025"
        )

    def test_rows_property(self) -> None:
        """
        Test that the rows property returns the correct value.

        Returns:
            None
        """
        self.assertEqual(self.fp1.rows, 2)

    def test_cols_property(self) -> None:
        """
        Test that the cols property returns the correct value.

        Returns:
            None
        """
        self.assertEqual(self.fp1.cols, 2)

    def test_name_property(self) -> None:
        """
        Test that the name property returns the correct value.

        Returns:
            None
        """
        self.assertEqual(self.fp1.name, "Test")

    def test_year_property(self) -> None:
        """
        Test that the year property returns the correct value.

        Returns:
            None
        """
        self.assertEqual(self.fp1.year, 2025)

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
        Test comparison with a non-Fingerprint object.

        Returns:
            None
        """
        self.assertFalse(self.fp1 == 123)

    def test_dimension_mismatch(self) -> None:
        """
        Test inequality when fingerprint dimensions differ.

        Returns:
            None
        """
        different_fp = Fingerprint([["A"]], "Test", 2025, 1, 1)
        self.assertFalse(self.fp1 == different_fp)

    def test_data_is_copied(self) -> None:
        """
        Test that the constructor stores a copy of the data rather than an alias.

        Returns:
            None
        """
        original_data = [["A", "B"], ["C", "D"]]
        fingerprint = Fingerprint(original_data, "Mini", 2025, 2, 2)
        original_data[0][0] = "Z"

        expected = Fingerprint([["A", "B"], ["C", "D"]], "Mini", 2025, 2, 2)
        self.assertTrue(fingerprint == expected)

    def test_invalid_row_count_raises(self) -> None:
        """
        Test that an incorrect number of rows raises ValueError.

        Returns:
            None
        """
        with self.assertRaises(ValueError):
            Fingerprint([["A", "B"]], "Bad", 2025, 2, 2)

    def test_invalid_col_count_raises(self) -> None:
        """
        Test that an incorrect number of columns raises ValueError.

        Returns:
            None
        """
        with self.assertRaises(ValueError):
            Fingerprint([["A"], ["B"]], "Bad", 2025, 2, 2)

    def test_from_file_reads_metadata_and_trims_whitespace(self) -> None:
        """
        Test that from_file reads metadata and ignores whitespace in pixel data.

        Returns:
            None
        """
        file_contents = "\n".join([
            "Mini",
            "2025",
            "2",
            "3",
            "A B C   ",
            "D\tE F"
        ])

        with tempfile.NamedTemporaryFile(
            "w",
            delete=False,
            encoding="utf-8"
        ) as temp_file:
            temp_file.write(file_contents)
            temp_name = temp_file.name

        try:
            fingerprint = Fingerprint.from_file(temp_name)
            expected = Fingerprint(
                [["A", "B", "C"], ["D", "E", "F"]],
                "Mini",
                2025,
                2,
                3
            )

            self.assertEqual(fingerprint.name, "Mini")
            self.assertEqual(fingerprint.year, 2025)
            self.assertEqual(fingerprint.rows, 2)
            self.assertEqual(fingerprint.cols, 3)
            self.assertTrue(fingerprint == expected)
        finally:
            os.remove(temp_name)

    def test_threshold_boundary_equal_to_threshold_returns_true(self) -> None:
        """
        Mutant test to verify that equality uses greater-than-or-equal comparison.

        Returns:
            None
        """
        Fingerprint.match_threshold = 0.75
        partial_fp = Fingerprint([["A", "B"], ["C", "X"]], "Test", 2025, 2, 2)
        self.assertTrue(self.fp1 == partial_fp)

    def test_one_pixel_difference_fails_with_higher_threshold(self) -> None:
        """
        Mutant test to verify that one different pixel can fail at a stricter threshold.

        Returns:
            None
        """
        Fingerprint.match_threshold = 0.76
        partial_fp = Fingerprint([["A", "B"], ["C", "X"]], "Test", 2025, 2, 2)
        self.assertFalse(self.fp1 == partial_fp)
