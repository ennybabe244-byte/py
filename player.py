import random

choices = ["rock", "paper", "scissors"]
attempts = 0
max_attempts = 3

computer = random.choice(choices)
player = input("Choose rock, paper, scissors: ")
print(computer)

if player == computer:
    print("it's a tie!")
elif (player == "scissors" and computer == "paper") or \
     (player == "paper" and computer == "rock") or \
     (player == "rock" and computer == "scissors"):
    print("you win!")
else:
    print("computer wins!")


while True:
    player = input("Enter a choice (scissors, paper, rock) or 'q' to quit: ").lower().strip()

    if player == "q":
        print(f"Thanks for playing.Total round played: {attempts}")
        break
    

    if player not in choices:
        print("Invalid choice. Please try again.\n")
        continue

    attempts += 1
    print(f"You have {attempts} attempts")
    computer = random.choice(choices)
    print (computer)
    if player == computer:
        print("it is a tie!")
    elif (player == "scissors" and computer == "paper") or (player == "paper" and computer == "rock") or (player == "rock" and computer == "scissors"):
        print("you win!")
    else:
        print("computer wins!")
        
    if attempts == max_attempts:
        print(f"\nGame Over! You have reached your limit of {max_attempts} rounds.")
        break