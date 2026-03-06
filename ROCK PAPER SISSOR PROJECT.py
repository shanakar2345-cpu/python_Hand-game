import random
choices = ["rock", "paper", "scissors"]
user_score = 0
computer_score = 0
for round in range(1, 4):
    print("\nRound", round)
    user = input("Enter rock, paper or scissors: ").strip().lower()
    if user not in choices:
        print("Invalid Choice")
        continue
    computer = random.choice(choices)
    print("Computer chose:", computer)
    if user == computer:
        print("Draw!")
    elif (user == "rock" and computer == "scissors") or (user == "paper" and computer == "rock") or (user == "scissors" and computer == "paper"):
        print("You win!")
        user_score += 1
    else:
        print("You lose!")
        computer_score += 1
    print("Score -> You:", user_score, "| Computer:", computer_score)
print("\nFinal Score:")
print("You:", user_score)
print("Computer:", computer_score)

if user_score > computer_score:
    print(" You won the game!")
elif computer_score > user_score:
    print(" Computer won the game!")
else:
    print("It's a Draw Game!")
