# Number Guessing Game

A beginner-friendly command-line game written in Python. The computer chooses a random number, and the player tries to guess it using hints.

## Features

- Random secret number between 1 and 100
- "Too high" and "too low" hints
- Input validation for non-integers and out-of-range guesses
- Attempt counter
- Option to play multiple rounds

## Requirements

- Python 3.8 or newer
- No third-party packages

## Run the game

```bash
python main.py
```

## Example gameplay

```text
=== Number Guessing Game ===

I am thinking of a number between 1 and 100.
Enter a number (1-100): 40
Too low. Try again!
Enter a number (1-100): 65
Too high. Try again!
Enter a number (1-100): 52
Correct! You guessed it in 3 attempt(s).

Would you like to play again? (y/n): n
Thanks for playing. Goodbye!
```

The secret number is random, so your actual game will differ.

## Run tests

From the project directory:

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
number-guessing-game/
├── main.py
├── tests/
│   └── test_game.py
├── README.md
└── .gitignore
```

## Concepts demonstrated

Variables, input/output, the `random` module, conditionals, `while` loops, functions, input validation, and automated testing with `unittest`.

## Limitations

This is a terminal-based, single-player game. It does not currently save high scores or provide difficulty levels.

## Possible future improvements

- Difficulty settings with different number ranges
- Best-score tracking
- Optional maximum number of attempts
