import random
import unittest

from fastapi.testclient import TestClient

from src.api.dependencies import get_clock, get_rng, get_trivia_client
from src.clients.trivia_client import TriviaQuestion
from src.db.engine import create_db_engine, create_session_factory, create_tables
from src.db.models.quiz import Quiz
from src.main import create_app
from src.services.quiz_service import QuizService
from test.fakes import FIXED_MOMENT, FakeTriviaClient, ManualClock


class DatabaseTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.engine = create_db_engine("sqlite://")
        create_tables(self.engine)
        session_factory = create_session_factory(self.engine)
        self.session = session_factory()
        self.clock = ManualClock(FIXED_MOMENT)
        # unittest runs addCleanup callbacks in LIFO order: close session before disposing engine.
        self.addCleanup(self.engine.dispose)
        self.addCleanup(self.session.close)

    def create_quiz(self, questions: list[TriviaQuestion]) -> Quiz:
        quiz_service = QuizService(
            self.session,
            FakeTriviaClient(questions=questions),
            random.Random(1),
            self.clock,
        )
        return quiz_service.create_quiz(len(questions), None)


class ApiTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.trivia_client = FakeTriviaClient()
        self.clock = ManualClock(FIXED_MOMENT)
        self.app = create_app("sqlite://")
        self.addCleanup(self.app.state.session_factory.kw["bind"].dispose)
        self.app.dependency_overrides[get_trivia_client] = lambda: self.trivia_client
        self.app.dependency_overrides[get_clock] = lambda: self.clock
        self.app.dependency_overrides[get_rng] = lambda: random.Random(1)
        self.client = TestClient(self.app)
        self.addCleanup(self.client.close)

    def create_quiz(self, questions: list[TriviaQuestion]) -> str:
        self.trivia_client = FakeTriviaClient(questions=questions)
        response = self.client.post("/api/quizzes", json={"question_count": len(questions)})
        return response.json()["id"]

    def start_attempt(self, quiz_id: str, nick: str) -> str:
        response = self.client.post(f"/api/quizzes/{quiz_id}/attempts", json={"nick": nick})
        return response.json()["attempt_id"]

    def answer_current_question(self, attempt_id: str, selected_index: int) -> None:
        question_response = self.client.get(f"/api/attempts/{attempt_id}/question")
        question_id = question_response.json()["question_id"]
        self.client.post(
            f"/api/attempts/{attempt_id}/answer",
            json={"question_id": question_id, "selected_index": selected_index},
        )
