from src.services.attempt_service import AttemptService
from src.services.leaderboard_service import LeaderboardService
from test.base import DatabaseTestCase
from test.fakes import make_boolean_trivia_question


class TestLeaderboardService(DatabaseTestCase):
    def test_get_leaderboard_contains_only_finished_attempts(self) -> None:
        # Arrange
        quiz = self.create_quiz([make_boolean_trivia_question("True")])
        attempt_service = AttemptService(self.session, self.clock)
        finished_attempt = attempt_service.start_attempt(quiz.id, "Finished")
        attempt_service.submit_answer(finished_attempt.id, quiz.questions[0].id, 0)
        attempt_service.start_attempt(quiz.id, "Pending")
        leaderboard_service = LeaderboardService(self.session)

        # Act
        entries = leaderboard_service.get_leaderboard(quiz.id)

        # Assert
        self.assertEqual([entry.nick for entry in entries], ["Finished"])
