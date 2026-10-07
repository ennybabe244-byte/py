# 🎮 Number Guessing Game

A Python number guessing game where the player chooses a difficulty level, receives a random number within the selected range, and tries to guess it within a limited number of attempts.

## Features

- 🎯 Random secret number generation
- 🎮 Three difficulty levels:
  - **Easy:** 1–100, 10 attempts
  - **Medium:** 1–150, 7 attempts
  - **Hard:** 1–200, 5 attempts
- 🔢 Attempt tracking
- ⚠️ Invalid-number input handling with `try` / `except`
- 💬 Hints when the guess is too high or too low
- 🏆 Score calculation based on attempts and difficulty
- 📊 Performance feedback based on score

## How the Game Works

1. The player selects **easy**, **medium**, or **hard**.
2. The game sets the number range, maximum attempts, and score multiplier.
3. Python generates a random secret number.
4. The player enters guesses.
5. The game tells the player whether the guess is too high or too low.
6. The game displays the remaining attempts.
7. If the player guesses correctly, the game calculates and displays their score.
8. The game gives performance feedback based on the score.
9. If all attempts are used, the secret number is revealed.

## Difficulty Settings

| Difficulty | Number Range | Attempts | Score Multiplier |
| Easy | 1–100 | 10 | 100 |
| Medium | 1–150 | 7 | 150 |
| Hard | 1–200 | 5 | 200 |

## Score System

The score is calculated using:

```text
(max_attempts - attempts + 1) × score_multiplier
```

The fewer attempts used, the higher the score.

### Performance Feedback

- **700 or more:** Excellent job!
- **400–699:** Good job!
- **Below 400:** Keep practicing!

## Python Code

<!-- ```python
import random

max_number = 0
max_attempts = 0
attempts = 1
won = False

while True:
    difficulty = input("select difficulty ([1]easy, medium, hard): ").lower().strip()

    if difficulty == "easy":
        max_number = 100
        max_attempts = 10
        score_multiplier = 100
        break

    elif difficulty == "medium":
        max_number = 150
        max_attempts = 7
        score_multiplier = 150
        break

    elif difficulty == "hard":
        max_number = 200
        max_attempts = 5
        score_multiplier = 200
        break

    else:
        print("Invalid difficulty. Please choose easy, medium, or hard.")

print(max_number)
print(max_attempts)

secret_number = random.randint(1, max_number)

print(f"""
    You selected {difficulty} difficulty.
    Guess a number between 1 and {max_number}.
    You have {max_attempts} attempts.
""")

remaining_attempts = max_attempts
status = True

while remaining_attempts > 0:
    try:
        guess = int(input("Enter your guess: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    remaining_attempts = max_attempts - attempts

    if guess < secret_number:
        print("Too low try higher")
        print(
            f"Attempts remaining: {remaining_attempts}"
            if remaining_attempts != 0
            else f"===========\nYou ran out of attempts!\nThe secret number was {secret_number}."
        )
        attempts = attempts + 1

    elif guess > secret_number:
        print("Too high try lower")
        print(
            f"Attempts remaining: {remaining_attempts}"
            if remaining_attempts != 0
            else f"===========\nYou ran out of attempts!\nThe secret number was {secret_number}."
        )
        attempts = attempts + 1

    else:
        print("Correct!")
        print(f"You got it in {attempts} attempts!")

        score = (max_attempts - attempts + 1) * score_multiplier
        print(f"Your score is: {score}")

        if score >= 700:
            print("Excellent job!")

        elif score >= 400:
            print("Good job!")

        else:
            print("Keep practicing!")

        remaining_attempts = 0
``` -->

## Concepts Practiced

This project practices:

- `import`
- Variables
- `input()`
- `.lower()`
- `.strip()`
- `if`, `elif`, and `else`
- `while` loops
- `try` / `except`
- `ValueError`
- `random.randint()`
- Comparison operators
- f-strings
- Arithmetic operators
- Boolean variables
- `break`
- Conditional expressions
- Score calculation

## Project Status

🚧 **In Progress**

The current version contains the core guessing-game mechanics and scoring system. Future improvements can include:

- Play again functionality
- A cleaner game-over flow
- Better input prompts
- Removing debug `print()` statements
- Organizing the game into functions
- A final polished version .
