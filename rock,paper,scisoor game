import random

print("""Welcome to Rock, Paper, Scissors Game!""")

computer_choice = ("rock", "paper", "scissors")

while True:
    user_input = input("Enter your choice (rock, paper, or scissors): ").lower()
    computer_random = random.choice(computer_choice)
    if user_input not in computer_choice :
        print("Choose the valid input")
        continue
    if user_input == computer_random:
        print("Match draw. Computer chose", computer_random)
    elif (user_input == "rock" and computer_random == "paper") or (user_input == "paper" and computer_random == "scissors") or (user_input == "scissors" and computer_random == "rock"):
        print("Good luck next time. Computer chose", computer_random)
    else:
        print("Congrats ! you win. Computer chose", computer_random)

    option = input("Do you want to continue (YES/NO): ").upper()

    if option == "YES":
        continue
    else:
        break