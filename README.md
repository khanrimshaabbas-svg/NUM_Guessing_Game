# Number Guessing Game (Python OOP)

A console-based number guessing game written in Python using **Object-Oriented Programming**.
The computer picks a secret number between 1 and 100, and you try to guess it with the help
of "Too High" and "Too Low" hints.

## Features
- Random number generated within a configurable range (default 1-100)
- Input validation: rejects text and numbers outside the range, and asks again
- Hints after every guess (Too High / Too Low)
- Counts the number of attempts and shows it when you win

## OOP concepts used
- **Class and objects:** all game logic lives in the `NumberGuessingGame` class
- **Encapsulation:** the secret number, range and attempts are kept inside the object
- **Single responsibility:** separate methods for input (`get_user_guess`), checking (`evaluate_guess`) and the game loop (`play`)

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/Number-Guessing-Game-Python.git
cd Number-Guessing-Game-Python
```

No external libraries are needed, only Python 3.6 or higher.

## Usage

```bash
python number_guessing_game.py
```

To change the range, edit the last lines of the file, for example:
```python
game = NumberGuessingGame(min_value=1, max_value=50)
```

## Sample run

```
🎯 Welcome to the Number Guessing Game!
Try to guess the number chosen by the computer.

Enter your guess (1-100): 69
📈 Too High! Try again.
Enter your guess (1-100): 30
📉 Too Low! Try again.
Enter your guess (1-100): 42
🎉 Congratulations! You guessed correctly in 3 attempts.
```

## Project structure
```
Number-Guessing-Game-Python/
├── number_guessing_game.py
├── README.md
├── LICENSE
└── .gitignore
```

## Tech stack
Python 3 (standard library only)

## Author
Rimsha Abbas

## License
MIT License - see the [LICENSE](LICENSE) file.
