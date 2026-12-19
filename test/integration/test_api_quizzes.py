from src.errors.upstream import UpstreamRateLimitedError
from test.base import ApiTestCase
from test.fakes import FakeTriviaClient


class TestApiQuizzes(ApiTestCase):
    def test_post_quiz_when_upstream_rate_limited_sets_retry_after_header(self) -> None:
        # Arrange
        self.trivia_client = FakeTriviaClient(error=UpstreamRateLimitedError())

        # Act
        response = self.client.post("/api/quizzes", json={"question_count": 1})

        # Assert
        self.assertEqual(response.headers["Retry-After"], "5")
