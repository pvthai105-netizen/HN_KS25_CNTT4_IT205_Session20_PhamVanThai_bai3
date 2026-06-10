import unittest
from bai3 import determine_winner


class TestMatches(unittest.TestCase):

    def test_team_a_win(self):
        match = {
            "team_a": "T1",
            "team_b": "GenG",
            "score_a": 2,
            "score_b": 0,
            "status": "Completed"
        }
        self.assertEqual(determine_winner(match), "T1")

    def test_draw(self):
        match = {
            "team_a": "T1",
            "team_b": "GenG",
            "score_a": 1,
            "score_b": 1,
            "status": "Completed"
        }
        self.assertEqual(determine_winner(match), "Draw")

    def test_not_started(self):
        match = {
            "team_a": "T1",
            "team_b": "GenG",
            "score_a": 0,
            "score_b": 0,
            "status": "Pending"
        }
        self.assertEqual(determine_winner(match), "Not Started")


if __name__ == "__main__":
    unittest.main()