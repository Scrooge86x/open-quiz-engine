import unittest
from datetime import datetime, timedelta

from src.logic.leaderboard_order import LeaderboardRow, sort_leaderboard_rows
from test.fakes import FIXED_MOMENT


def make_row(
    nick: str,
    score: int = 1,
    duration_seconds: float = 10.0,
    finished_at: datetime = FIXED_MOMENT,
) -> LeaderboardRow:
    return LeaderboardRow(
        nick=nick,
        score=score,
        duration_seconds=duration_seconds,
        finished_at=finished_at,
    )


class TestLeaderboardOrder(unittest.TestCase):
    def test_sort_leaderboard_rows_orders_by_score_descending(self) -> None:
        # Arrange
        rows = [
            make_row("A", score=1),
            make_row("B", score=3),
            make_row("C", score=2),
        ]

        # Act
        sorted_nicks = [row.nick for row in sort_leaderboard_rows(rows)]

        # Assert
        self.assertEqual(sorted_nicks, ["B", "C", "A"])

    def test_sort_leaderboard_rows_with_equal_score_prefers_shorter_duration(self) -> None:
        # Arrange
        rows = [
            make_row("A", score=2, duration_seconds=20.0),
            make_row("B", score=2, duration_seconds=10.0),
        ]

        # Act
        sorted_nicks = [row.nick for row in sort_leaderboard_rows(rows)]

        # Assert
        self.assertEqual(sorted_nicks, ["B", "A"])

    def test_sort_leaderboard_rows_with_equal_score_and_duration_prefers_earlier_finish(
        self,
    ) -> None:
        # Arrange
        rows = [
            make_row("A", finished_at=FIXED_MOMENT + timedelta(seconds=1)),
            make_row("B", finished_at=FIXED_MOMENT),
        ]

        # Act
        sorted_nicks = [row.nick for row in sort_leaderboard_rows(rows)]

        # Assert
        self.assertEqual(sorted_nicks, ["B", "A"])
