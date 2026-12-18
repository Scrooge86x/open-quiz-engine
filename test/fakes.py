import json
from collections.abc import Callable
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

from src.clients.trivia_client import TriviaQuestion
from src.config import QUESTION_TYPE_BOOLEAN, QUESTION_TYPE_MULTIPLE

FIXED_MOMENT = datetime(2026, 1, 1, 12, 0, 0)
FIXTURES_DIR = Path(__file__).resolve().parent / "fixtures"


class FakeTriviaClient:
    def __init__(
        self,
        questions: list[TriviaQuestion] | None = None,
        error: Exception | None = None,
    ) -> None:
        self._questions = list(questions) if questions is not None else []
        self._error = error

    def fetch_questions(
        self,
        question_count: int,
        difficulty: str | None = None,
    ) -> list[TriviaQuestion]:
        if self._error is not None:
            raise self._error
        return list(self._questions)


def make_trivia_question(**overrides: Any) -> TriviaQuestion:
    defaults: dict[str, Any] = {
        "question_type": QUESTION_TYPE_MULTIPLE,
        "difficulty": "easy",
        "category": "Science",
        "text": "Which planet is known as the Red Planet?",
        "correct_answer": "Mars",
        "incorrect_answers": ["Venus", "Jupiter", "Saturn"],
    }
    defaults.update(overrides)
    return TriviaQuestion(**defaults)


def make_boolean_trivia_question(
    correct_answer: str = "True",
    **overrides: Any,
) -> TriviaQuestion:
    incorrect_answer = "False" if correct_answer == "True" else "True"
    defaults: dict[str, Any] = {
        "question_type": QUESTION_TYPE_BOOLEAN,
        "text": "The Earth orbits the Sun.",
        "correct_answer": correct_answer,
        "incorrect_answers": [incorrect_answer],
    }
    defaults.update(overrides)
    return make_trivia_question(**defaults)


def fixed_clock(moment: datetime) -> Callable[[], datetime]:
    def _clock() -> datetime:
        return moment

    return _clock


class ManualClock:
    def __init__(self, start: datetime) -> None:
        self._current = start

    def __call__(self) -> datetime:
        return self._current

    def advance(self, seconds: float) -> None:
        self._current += timedelta(seconds=seconds)


def load_fixture(name: str) -> dict[str, Any]:
    fixture_path = FIXTURES_DIR / name
    with fixture_path.open(encoding="utf-8") as fixture_file:
        return json.load(fixture_file)
