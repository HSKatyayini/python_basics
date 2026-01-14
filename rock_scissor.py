import random
# Rock
print('''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
''')

# Paper
print('''
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
''')

# Scissors
print('''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
''')
import random

print("🎮 Rock Paper Scissors Game")
print("Choices: rock, paper, scissors")

user_choice = input("Enter your choice: ").lower()

choices = ["rock", "paper", "scissors"]
computer_choice = random.choice(choices)

print("You chose:", user_choice)
print("Computer chose:", computer_choice)

if user_choice not in choices:
    print("❌ Invalid choice")
elif user_choice == computer_choice:
    print("🤝 It's a tie!")
elif (
    (user_choice == "rock" and computer_choice == "scissors") or
    (user_choice == "scissors" and computer_choice == "paper") or
    (user_choice == "paper" and computer_choice == "rock")
):
    print("🎉 You win!")
else:
    print("💻 Computer wins!")
r


