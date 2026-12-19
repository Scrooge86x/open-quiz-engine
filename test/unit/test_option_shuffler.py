import random
import unittest

from src.logic.option_shuffler import build_options


class TestOptionShuffler(unittest.TestCase):
    def test_build_options_for_boolean_with_false_answer_returns_fixed_order_and_index_one(
        self,
    ) -> None:
        # Arrange
        rng = random.Random(1)

        # Act
        result = build_options("boolean", "False", ["True"], rng)

        # Assert
        self.assertEqual(result, (["True", "False"], 1))

    def test_build_options_for_multiple_correct_index_points_to_correct_answer(self) -> None:
        # Arrange
        rng = random.Random(1)

        # Act
        options, index = build_options("multiple", "Mars", ["Venus", "Jupiter", "Saturn"], rng)

        # Assert
        self.assertEqual(options[index], "Mars")
