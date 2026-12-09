"""
Number Guessing Game (Object-Oriented Python)
Author: Rimsha Abbas
---------------------------------------------
The computer picks a random number and the player tries to guess it,
getting "Too High" / "Too Low" hints until the guess is correct.

Run: python number_guessing_game.py
"""

import random


class NumberGuessingGame:
    """
    NumberGuessingGame class handles the complete logic of the game.

    Features:
    - Generates a random number within a defined range
    - Takes user input with validation
    - Provides hints (Too High / Too Low)
    - Tracks number of attempts
    """

    def __init__(self, min_value: int = 1, max_value: int = 100):
        """Initialize the game with a range and a randomly generated number."""
        self.min_value = min_value
        self.max_value = max_value
        self.target_number = random.randint(self.min_value, self.max_value)
        self.attempts = 0

    def get_user_guess(self) -> int:
        """
        Prompt the user to enter a valid integer within the defined range.
        Keeps asking until valid input is provided.
        """
        while True:
            try:
                guess = int(input(f"Enter your guess ({self.min_value}-{self.max_value}): "))

                # Validate range
                if guess < self.min_value or guess > self.max_value:
                    print(f"⚠ Please enter a number between {self.min_value} and {self.max_value}")
                    continue

                return guess

            except ValueError:
                print("❌ Invalid input. Please enter a numeric value.")

    def evaluate_guess(self, guess: int) -> bool:
        """
        Compare the user's guess with the target number.

        Returns:
            bool: True if the guess is correct, False otherwise
        """
        if guess < self.target_number:
            print("📉 Too Low! Try again.")
            return False
        elif guess > self.target_number:
            print("📈 Too High! Try again.")
            return False
        else:
            print(f"🎉 Congratulations! You guessed correctly in {self.attempts} attempts.")
            return True

    def play(self) -> None:
        """
        Main game loop.
        Continuously asks the user to guess until the correct number is found.
        """
        print("\n🎯 Welcome to the Number Guessing Game!")
        print("Try to guess the number chosen by the computer.\n")

        while True:
            guess = self.get_user_guess()
            self.attempts += 1

            if self.evaluate_guess(guess):
                break


# Entry point of the program
if __name__ == "__main__":
    game = NumberGuessingGame()
    game.play()
