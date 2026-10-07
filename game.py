import random

max_number = 0
max_attempts = 0
attempts = 1
won = False

while True:
    difficulty = input("select difficulty (easy, medium, hard): ").lower().strip()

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

secret_number = random.randint(1,max_number)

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

    if guess < secret_number :
        print("Too low try higher")
        print(f"Attempts remaining: {remaining_attempts}" if remaining_attempts != 0 else f"===========\nYou ran out of attempts!\nThe secret number was {secret_number}.")
        attempts = attempts + 1
    elif guess > secret_number:
        print("Too high try lower")
        print(f"Attempts remaining: {remaining_attempts}" if remaining_attempts != 0 else f"===========\nYou ran out of attempts!\nThe secret number was {secret_number}.")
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

   