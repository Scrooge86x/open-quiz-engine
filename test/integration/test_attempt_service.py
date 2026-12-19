import contextlib

from src.errors.conflict import AttemptFinishedError, WrongQuestionError
from src.errors.validation import InvalidOptionError
from src.services.attempt_service import AttemptService
from test.base import DatabaseTestCase
from test.fakes import make_boolean_trivia_question


class TestAttemptService(DatabaseTestCase):
    def setUp(self) -> None:
        super().setUp()
        self.quiz = self.create_quiz(
            [
                make_boolean_trivia_question("True"),
                make_boolean_trivia_question("False", text="The Sun orbits the Earth."),
            ]
        )
        self.service = AttemptService(self.session, self.clock)
        self.first_id = self.quiz.questions[0].id
        self.second_id = self.quiz.questions[1].id

    def _submit_both_answers(
        self,
        attempt_id: str,
        first_index: int = 0,
        second_index: int = 1,
    ) -> None:
        self.service.submit_answer(attempt_id, self.first_id, first_index)
        self.service.submit_answer(attempt_id, self.second_id, second_index)

    def test_submit_one_correct_and_one_wrong_answer_gives_score_one(self) -> None:
        # Arrange
        attempt = self.service.start_attempt(self.quiz.id, "Ala")

        # Act
        self._submit_both_answers(attempt.id, first_index=0, second_index=0)
        result = self.service.get_result(attempt.id)

        # Assert
        self.assertEqual(result.score, 1)

    def test_submit_answer_advances_to_next_question(self) -> None:
        # Arrange
        attempt = self.service.start_attempt(self.quiz.id, "Ala")

        # Act
        self.service.submit_answer(attempt.id, self.first_id, 0)
        next_question = self.service.get_current_question(attempt.id)

        # Assert
        self.assertEqual(next_question.id, self.second_id)

    def test_submit_last_answer_marks_attempt_finished(self) -> None:
        # Arrange
        attempt = self.service.start_attempt(self.quiz.id, "Ala")

        # Act
        self._submit_both_answers(attempt.id)
        updated_attempt = self.service.get_attempt(attempt.id)

        # Assert
        self.assertTrue(updated_attempt.is_finished)

    def test_submit_answer_for_other_question_raises_wrong_question_error(self) -> None:
        # Arrange
        attempt = self.service.start_attempt(self.quiz.id, "Ala")

        # Act & Assert
        with self.assertRaises(WrongQuestionError):
            self.service.submit_answer(attempt.id, self.second_id, 0)

    def test_submit_answer_with_invalid_option_leaves_attempt_unchanged(self) -> None:
        # Arrange
        attempt = self.service.start_attempt(self.quiz.id, "Ala")

        # Act
        with contextlib.suppress(InvalidOptionError):
            self.service.submit_answer(attempt.id, self.first_id, 5)
        reloaded_attempt = self.service.get_attempt(attempt.id)

        # Assert
        self.assertEqual((reloaded_attempt.current_position, reloaded_attempt.score), (0, 0))

    def test_get_result_for_finished_attempt_returns_duration_in_seconds(self) -> None:
        # Arrange
        attempt = self.service.start_attempt(self.quiz.id, "Ala")

        # Act
        self.service.submit_answer(attempt.id, self.first_id, 0)
        self.clock.advance(12.5)
        self.service.submit_answer(attempt.id, self.second_id, 1)
        result = self.service.get_result(attempt.id)

        # Assert
        self.assertEqual(result.duration_seconds, 12.5)

    def test_get_current_question_for_finished_attempt_raises_attempt_finished_error(self) -> None:
        # Arrange
        attempt = self.service.start_attempt(self.quiz.id, "Ala")
        self._submit_both_answers(attempt.id)

        # Act & Assert
        with self.assertRaises(AttemptFinishedError):
            self.service.get_current_question(attempt.id)
