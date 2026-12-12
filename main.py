"""A beginner-friendly command-line number guessing game."""

import random


def get_valid_guess(minimum: int, maximum: int) -> int:
    """Ask until the player enters an integer within the allowed range."""
    while True:
        raw_guess = input(f"Enter a number ({minimum}-{maximum}): ").strip()
        try:
            guess = int(raw_guess)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if not minimum <= guess <= maximum:
            print(f"Your guess must be between {minimum} and {maximum}.")
            continue
        return guess


def play_game(minimum: int = 1, maximum: int = 100) -> int:
    """Run one round and return the number of attempts used."""
    secret_number = random.randint(minimum, maximum)
    attempts = 0

    print(f"\nI am thinking of a number between {minimum} and {maximum}.")
    while True:
        guess = get_valid_guess(minimum, maximum)
        attempts += 1

        if guess < secret_number:
            print("Too low. Try again!")
        elif guess > secret_number:
            print("Too high. Try again!")
        else:
            print(f"Correct! You guessed it in {attempts} attempt(s).")
            return attempts


def ask_to_play_again() -> bool:
    """Return True for yes, False for no; reject other answers."""
    while True:
        answer = input("\nWould you like to play again? (y/n): ").strip().lower()
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("Please enter y or n.")


def main() -> None:
    """Start and manage repeated game rounds."""
    print("=== Number Guessing Game ===")
    while True:
        play_game()
        if not ask_to_play_again():
            print("Thanks for playing. Goodbye!")
            break


if __name__ == "__main__":
    main()
