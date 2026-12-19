import random

from src.errors.validation import NotEnoughQuestionsError
from src.services.quiz_service import QuizService
from test.base import DatabaseTestCase
from test.fakes import FakeTriviaClient, make_trivia_question


class TestQuizService(DatabaseTestCase):
    def test_create_quiz_stores_questions_in_received_order(self) -> None:
        # Arrange
        trivia_questions = [
            make_trivia_question(text="First"),
            make_trivia_question(text="Second"),
            make_trivia_question(text="Third"),
        ]
        quiz_service = QuizService(
            self.session,
            FakeTriviaClient(questions=trivia_questions),
            random.Random(1),
            self.clock,
        )

        # Act
        quiz = quiz_service.create_quiz(3, None)

        # Assert
        self.assertEqual(
            [(question.position, question.text) for question in quiz.questions],
            [(0, "First"), (1, "Second"), (2, "Third")],
        )

    def test_create_quiz_stores_decoded_text(self) -> None:
        # Arrange
        trivia_questions = [make_trivia_question(text="What is &quot;2 &amp; 2&quot;?")]
        quiz_service = QuizService(
            self.session,
            FakeTriviaClient(questions=trivia_questions),
            random.Random(1),
            self.clock,
        )

        # Act
        quiz = quiz_service.create_quiz(1, None)

        # Assert
        self.assertEqual(quiz.questions[0].text, 'What is "2 & 2"?')

    def test_create_quiz_with_empty_upstream_result_raises_not_enough_questions_error(self) -> None:
        # Arrange
        quiz_service = QuizService(
            self.session,
            FakeTriviaClient(questions=[]),
            random.Random(1),
            self.clock,
        )

        # Act & Assert
        with self.assertRaises(NotEnoughQuestionsError):
            quiz_service.create_quiz(5, None)
