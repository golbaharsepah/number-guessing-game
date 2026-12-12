"""Automated tests for the number guessing game."""

import unittest
from unittest.mock import patch

import main


class NumberGuessingGameTests(unittest.TestCase):
    @patch("builtins.input", side_effect=["abc", "5"])
    def test_invalid_then_valid_guess(self, mocked_input):
        self.assertEqual(main.get_valid_guess(1, 10), 5)

    @patch("builtins.input", side_effect=["0", "11", "7"])
    def test_out_of_range_guesses_are_rejected(self, mocked_input):
        self.assertEqual(main.get_valid_guess(1, 10), 7)

    @patch("builtins.input", side_effect=["  8  "])
    def test_whitespace_is_accepted_around_integer(self, mocked_input):
        self.assertEqual(main.get_valid_guess(1, 10), 8)

    @patch("builtins.input", side_effect=["4", "9"])
    @patch("main.random.randint", return_value=9)
    def test_game_counts_attempts(self, mocked_random, mocked_input):
        self.assertEqual(main.play_game(1, 10), 2)

    @patch("builtins.input", side_effect=["3"])
    @patch("main.random.randint", return_value=3)
    def test_first_guess_can_be_correct(self, mocked_random, mocked_input):
        self.assertEqual(main.play_game(1, 10), 1)

    @patch("builtins.input", side_effect=["y"])
    def test_replay_yes(self, mocked_input):
        self.assertTrue(main.ask_to_play_again())

    @patch("builtins.input", side_effect=["n"])
    def test_replay_no(self, mocked_input):
        self.assertFalse(main.ask_to_play_again())

    @patch("builtins.input", side_effect=["maybe", "yes"])
    def test_invalid_replay_answer_is_rejected(self, mocked_input):
        self.assertTrue(main.ask_to_play_again())

    def test_random_number_is_within_requested_range(self):
        for _ in range(100):
            value = main.random.randint(1, 100)
            self.assertGreaterEqual(value, 1)
            self.assertLessEqual(value, 100)

    def test_game_default_range(self):
        self.assertEqual(main.play_game.__defaults__, (1, 100))

    def test_guess_bounds_are_inclusive(self):
        with patch("builtins.input", side_effect=["1"]):
            self.assertEqual(main.get_valid_guess(1, 10), 1)


if __name__ == "__main__":
    unittest.main()
