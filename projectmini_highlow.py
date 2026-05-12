print("""This project is a number guessing game.\nThe user guess a number and the code tells them \nif it's the right number or not.""")

import random

low = 1
high = 1000
random_number = random.randint(1, 1000)
guess = ""
num_guesses = 0
max_tries = 10

while guess != random_number and num_guesses < max_tries:
    suggestion = low + (high - low)//2
    print(f"\n[HINT] Range {low} to {high}. Try {suggestion}. ")

    user_input= input("Guess the number: ")

    if user_input.isdigit():
        guess = int(user_input)
        num_guesses += 1
        if guess > random_number:
            print("Your guess is too high.")
            high = guess - 1
        elif guess < random_number:
            print("Your guess is too low.")
            low = guess + 1

    else:
        print("Input a number.")

if guess == random_number:
    print("You guessed the number.")
    print(f"You guessed it in {num_guesses} guesses ")
else:
    print("You're out of guesses.")


