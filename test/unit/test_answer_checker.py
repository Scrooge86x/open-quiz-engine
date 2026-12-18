import unittest

from src.errors.validation import InvalidOptionError
from src.logic.answer_checker import validate_option_index


class TestAnswerChecker(unittest.TestCase):
    def test_validate_option_index_with_index_equal_to_count_raises_invalid_option_error(
        self,
    ) -> None:
        # Arrange
        selected_index = 4
        option_count = 4

        # Act & Assert
        with self.assertRaises(InvalidOptionError):
            validate_option_index(selected_index, option_count)
