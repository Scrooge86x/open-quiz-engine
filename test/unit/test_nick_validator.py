import unittest

from src.errors.validation import InvalidNickError
from src.logic.nick_validator import validate_nick


class TestNickValidator(unittest.TestCase):
    def test_validate_nick_with_surrounding_spaces_returns_trimmed_nick(self) -> None:
        # Arrange
        raw_nick = "  Ala "

        # Act
        validated_nick = validate_nick(raw_nick)

        # Assert
        self.assertEqual(validated_nick, "Ala")

    def test_validate_nick_with_only_spaces_raises_invalid_nick_error(self) -> None:
        # Arrange
        raw_nick = "   "

        # Act & Assert
        with self.assertRaises(InvalidNickError):
            validate_nick(raw_nick)

    def test_validate_nick_with_31_characters_raises_invalid_nick_error(self) -> None:
        # Arrange
        raw_nick = "a" * 31

        # Act & Assert
        with self.assertRaises(InvalidNickError):
            validate_nick(raw_nick)

    def test_validate_nick_with_control_character_raises_invalid_nick_error(self) -> None:
        # Arrange
        raw_nick = "a\x07b"

        # Act & Assert
        with self.assertRaises(InvalidNickError):
            validate_nick(raw_nick)
