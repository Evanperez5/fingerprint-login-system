"""
Handles logging in with fingerprint authentication.
"""

from __future__ import annotations
import sys

sys.path.append(".")

from src.fingerprint import Fingerprint


class MaxTriesExceededError(Exception):
    """Custom exception raised when maximum authentication attempts are exceeded."""


class Login:  # pylint: disable=too-few-public-methods
    """Class to handle login attempts with fingerprint authentication."""

    def __init__(self, original: Fingerprint, max_tries: int = 3) -> None:
        """
        Initialize a Login object.

        Args:
            original (Fingerprint): The original fingerprint to authenticate against.
            max_tries (int): Maximum number of failed attempts allowed.

        Returns:
            None
        """
        self._original = original
        self._max_tries = max_tries
        self.__failed_attempts = 0

    def authenticate(self, fp: Fingerprint, match_threshold: float = 0.9) -> bool:
        """
        Authenticate a fingerprint against the original fingerprint.

        Args:
            fp (Fingerprint): The fingerprint to compare.
            match_threshold (float): Threshold required for a match.

        Returns:
            bool: True if access is granted, False if access is denied but not yet
                locked out.

        Raises:
            MaxTriesExceededError: If the user has reached or exceeded max tries.
        """
        if self.__failed_attempts >= self._max_tries:
            raise MaxTriesExceededError()

        Fingerprint.match_threshold = float(match_threshold)

        if fp == self._original:
            self.__failed_attempts = 0
            return True

        self.__failed_attempts += 1

        if self.__failed_attempts >= self._max_tries:
            raise MaxTriesExceededError()

        return False
