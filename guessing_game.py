# secret_word = "dog"
# guess = ""
# guess_count = float(0)
# guess_limit = float(5)
# out_of_guesses = False
#
# while guess != secret_word and not out_of_guesses:
#     if guess_count < guess_limit:
#         guess = input("Guess the word: ")
#         guess_count += 1
#         if guess == secret_word:
#             break
#         else:
#             if guess_count == round(guess_limit*0.6):
#                 print("Wrong again. Let me give you a hint.")
#                 print("It's an animal.")
#             elif guess_count == round(guess_limit*0.8):
#                     print("Another hint, it's a pet!")
#     else:
#         out_of_guesses = True
#
# if out_of_guesses:
#     print("Sorry your out of guesses.Try again.")
# else:
#     print("CONGRATULATIONS, YOU WIN!")

import random

highest_age = 120
actual_age = random.randint(1, highest_age)
guess = ""

print(actual_age)
print("How old is Jorge?" )

while guess != actual_age:
    guess = float(input("Guess his age: "))

    if guess == 0:
        print("Better luck next time.")
        break

    if guess < actual_age:
        print("Guess a bit higher.")
    elif guess > actual_age:
        print("A little bit higher.")
    elif guess == actual_age:
        print("Alright!")







