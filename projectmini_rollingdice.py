
print("""This is a dice game.\nIt's going to be first to 3.\nThe higher the number wins.""")

import random

user_score = 0
computer_score = 0
winner = 3

while user_score < 3 and computer_score < 3:
    user_choice = random.randint(1, 6)
    computer_choice = random.randint(1, 6)

    input("\nPress Enter to roll the dice.")

    print(f"My roll: {user_choice}")
    print(f"Computer's roll: {computer_choice}")

    if user_choice > computer_choice:
        user_score += 1
        print("You won this round!")
    elif computer_choice > user_choice:
        computer_score += 1
        print("Computer won this round.")
    else:
        print("It's a tie! No points for both.")
        continue
if user_score == winner:
    print("Congratulations! You won!")
else:
    print("Boo! Computer won!")



