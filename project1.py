#TRIVIA GAME

#random question generator
#where to get the answers
#score counter

import random
from sample_dictionaries import random_questions

# these statements are meant to create a random choice without repeating the previous questions
questions = list(random_questions.keys())
random.shuffle(questions)

print("Welcome to the TRIVIA GAME")
guess = ""
correct_answer_count = 0
total_questions_answered = 0

def get_random_qa():
    random_q = questions.pop()
    correct_a = random_questions[random_q]
    return random_q, correct_a

while total_questions_answered < 10:
    question, correct_a = get_random_qa()
    print(f"Question: {question}")
    guess = input("What's your answer: ")
    total_questions_answered += 1
    if guess.lower() == correct_a.lower():
        print("You got it right!")
        correct_answer_count += 1

    else:
        print("Better luck next time. The answer is:", correct_a)

if total_questions_answered == 10:
    print("You've reached the end of the game")
    print(f"You've scored: {correct_answer_count}/{total_questions_answered}")






