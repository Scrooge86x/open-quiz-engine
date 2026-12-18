import unittest
from collections.abc import Callable

import httpx

from src.clients.trivia_client import HttpTriviaClient, TriviaQuestion
from src.errors.upstream import UpstreamRateLimitedError, UpstreamUnavailableError
from src.errors.validation import NotEnoughQuestionsError
from test.fakes import load_fixture


def build_client(handler: Callable[[httpx.Request], httpx.Response]) -> HttpTriviaClient:
    return HttpTriviaClient(client=httpx.Client(transport=httpx.MockTransport(handler)))


class TestHttpTriviaClient(unittest.TestCase):
    def test_fetch_questions_with_code_zero_returns_questions(self) -> None:
        # Arrange
        payload = load_fixture("sample_response.json")
        trivia_client = build_client(lambda request: httpx.Response(200, json=payload))
        expected_first = TriviaQuestion(
            question_type="multiple",
            difficulty="easy",
            category="Animals",
            text="Which animal is called &quot;the king of the jungle&quot;?",
            correct_answer="Lion",
            incorrect_answers=["Tiger", "Bear", "Wolf"],
        )

        # Act
        fetched_questions = trivia_client.fetch_questions(question_count=2, difficulty=None)

        # Assert
        self.assertEqual(fetched_questions[0], expected_first)

    def test_fetch_questions_with_code_one_raises_not_enough_questions_error(self) -> None:
        # Arrange
        payload = load_fixture("response_code_1.json")
        trivia_client = build_client(lambda request: httpx.Response(200, json=payload))

        # Act & Assert
        with self.assertRaises(NotEnoughQuestionsError):
            trivia_client.fetch_questions(question_count=2, difficulty=None)

    def test_fetch_questions_with_code_five_raises_upstream_rate_limited_error(self) -> None:
        # Arrange
        payload = load_fixture("response_code_5.json")
        trivia_client = build_client(lambda request: httpx.Response(200, json=payload))

        # Act & Assert
        with self.assertRaises(UpstreamRateLimitedError):
            trivia_client.fetch_questions(question_count=2, difficulty=None)

    def test_fetch_questions_with_network_error_raises_upstream_unavailable_error(self) -> None:
        # Arrange
        def raise_connect_error(request: httpx.Request) -> httpx.Response:
            raise httpx.ConnectError("network down")

        trivia_client = build_client(raise_connect_error)

        # Act & Assert
        with self.assertRaises(UpstreamUnavailableError):
            trivia_client.fetch_questions(question_count=2, difficulty=None)
