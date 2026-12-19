from test.base import ApiTestCase
from test.fakes import make_trivia_question


class TestApiAttempts(ApiTestCase):
    def test_get_question_response_has_only_public_fields(self) -> None:
        # Arrange
        quiz_id = self.create_quiz([make_trivia_question()])
        attempt_id = self.start_attempt(quiz_id, "Alice")

        # Act
        response = self.client.get(f"/api/attempts/{attempt_id}/question")

        # Assert
        self.assertEqual(
            set(response.json().keys()),
            {
                "question_id",
                "position",
                "question_count",
                "text",
                "category",
                "difficulty",
                "options",
            },
        )

    def test_post_attempt_with_empty_nick_returns_422_invalid_nick(self) -> None:
        # Arrange
        quiz_id = self.create_quiz([make_trivia_question()])

        # Act
        response = self.client.post(f"/api/quizzes/{quiz_id}/attempts", json={"nick": "   "})

        # Assert
        self.assertEqual((response.status_code, response.json()["error"]), (422, "invalid_nick"))
