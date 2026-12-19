from test.base import ApiTestCase
from test.fakes import make_boolean_trivia_question


class TestApiLeaderboard(ApiTestCase):
    def test_get_leaderboard_after_two_finished_attempts_returns_better_score_first(self) -> None:
        # Arrange
        quiz_id = self.create_quiz([make_boolean_trivia_question("True")])
        low_attempt_id = self.start_attempt(quiz_id, "Low")
        self.answer_current_question(low_attempt_id, 1)
        high_attempt_id = self.start_attempt(quiz_id, "High")
        self.answer_current_question(high_attempt_id, 0)

        # Act
        response = self.client.get(f"/api/quizzes/{quiz_id}/leaderboard")

        # Assert
        self.assertEqual([row["nick"] for row in response.json()], ["High", "Low"])
