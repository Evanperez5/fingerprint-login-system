"""
Stores data for a user's fingerprint, including the pixel data and metadata such as
name and year.
"""

from __future__ import annotations
from typing import ClassVar


class Fingerprint:  # pylint: disable=too-few-public-methods
    """Class to represent a fingerprint with associated metadata."""

    match_threshold: ClassVar[float] = 0.9

    def __init__(
        self,
        data: list[list[str]],
        name: str,
        year: int,
        rows: int,
        cols: int
    ) -> None:
        """
        Initialize a Fingerprint object with the given data and metadata.

        Args:
            data (list[list[str]]): 2D list representing the fingerprint pixels.
            name (str): Name associated with the fingerprint.
            year (int): Year the fingerprint was recorded.
            rows (int): Number of rows in the fingerprint data.
            cols (int): Number of columns in the fingerprint data.

        Raises:
            ValueError: If the data dimensions do not match rows and cols.
        """
        if len(data) != rows:
            raise ValueError("Row count does not match data.")

        for row in data:
            if len(row) != cols:
                raise ValueError("Column count does not match data.")

        self._data = [row[:] for row in data]
        self._name = name
        self._year = year
        self._rows = rows
        self._cols = cols

    @classmethod
    def from_file(cls, filename: str) -> Fingerprint:
        """
        Create a Fingerprint object by reading fingerprint data from a file.

        Args:
            filename (str): The path to the file containing the fingerprint data.

        Returns:
            Fingerprint: A new instance of the Fingerprint class initialized with
                the data from the file.

        Raises:
            FileNotFoundError: If the specified file does not exist.
        """
        with open(filename, "r", encoding="utf-8") as file:
            lines = [line.rstrip() for line in file]

        name = lines[0]
        year = int(lines[1])
        rows = int(lines[2])
        cols = int(lines[3])

        data: list[list[str]] = []
        for line in lines[4:]:
            cleaned_line = "".join(char for char in line if not char.isspace())
            if cleaned_line != "":
                data.append(list(cleaned_line))

        return cls(data, name, year, rows, cols)

    @property
    def rows(self) -> int:
        """
        Get the number of rows in the fingerprint data.

        Returns:
            int: The number of rows.
        """
        return self._rows

    @property
    def cols(self) -> int:
        """
        Get the number of columns in the fingerprint data.

        Returns:
            int: The number of columns.
        """
        return self._cols

    @property
    def name(self) -> str:
        """
        Get the name associated with the fingerprint.

        Returns:
            str: The fingerprint name.
        """
        return self._name

    @property
    def year(self) -> int:
        """
        Get the year the fingerprint was recorded.

        Returns:
            int: The recording year.
        """
        return self._year

    def __str__(self) -> str:
        """
        Return a string representation of the fingerprint.

        Returns:
            str: Formatted fingerprint description.
        """
        return f"Fingerprint for: {self._name}. Year recorded: {self._year}"

    def __eq__(self, other: object) -> bool:
        """
        Compare this fingerprint to another fingerprint.

        Args:
            other (object): The object to compare against.

        Returns:
            bool: True if the fingerprints match within the threshold, otherwise
                False.
        """
        if not isinstance(other, Fingerprint):
            return False

        if self.rows != other.rows or self.cols != other.cols:
            return False

        total_pixels = self.rows * self.cols
        match_count = 0

        for row_index in range(self.rows):
            for col_index in range(self.cols):
                if self._data[row_index][col_index] == other._data[row_index][col_index]:
                    match_count += 1

        accuracy = match_count / total_pixels
        return accuracy >= Fingerprint.match_threshold
