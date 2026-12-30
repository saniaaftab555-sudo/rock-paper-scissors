import random

CHOICES = ["rock", "paper", "scissors"]
SHORTCUTS = {"r": "rock", "p": "paper", "s": "scissors", "q": "quit"}

user_score = 0
computer_score = 0
draws = 0

print("=== Rock, Paper, Scissors ===")

while True:
    user_choice = input("\nChoose rock (r), paper (p), scissors (s) or quit (q): ")
    user_choice = user_choice.strip().lower()
    user_choice = SHORTCUTS.get(user_choice, user_choice)

    if user_choice == "quit":
        break

    if user_choice not in CHOICES:
        print("Invalid choice, please try again.")
        continue

    computer_choice = random.choice(CHOICES)
    print(f"You chose: {user_choice.title()}")
    print(f"Computer chose: {computer_choice.title()}")

    if user_choice == computer_choice:
        print("It's a Draw!")
        draws += 1
    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "scissors" and computer_choice == "paper")
        or (user_choice == "paper" and computer_choice == "rock")
    ):
        print("You win this round!")
        user_score += 1
    else:
        print("Computer wins this round!")
        computer_score += 1

    print(f"Score -> You: {user_score} | Computer: {computer_score} | Draws: {draws}")

print("\n=== Final Score ===")
print(f"You: {user_score}")
print(f"Computer: {computer_score}")
print(f"Draws: {draws}")

if user_score > computer_score:
    print("Congratulations, you won the game!")
elif computer_score > user_score:
    print("The computer won the game.")
else:
    print("The game is tied.")

print("Thanks for playing!")
