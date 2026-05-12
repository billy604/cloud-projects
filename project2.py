#RANDOM PASSWORD GENERATOR

#collect user preferences
    # -length of password
    # -should contain uppercase
    # -should contain special characters
    # -should contain digits

#FIRST EXAMPLE:
# import random
# import string
#
# length = int(input("How long do you want your password?> "))
# print("""Choose characters from these set:
#     A.Lowercase Letters
#     B.Uppercase Letters
#     C.Digits
#     D.Punctuations
#     E.Done""")
#
# characterList = ""
#
# while True:
#     choice= (input("Choose set/s (A,B,C,D) or E to finish: ")).upper()
#
#     if choice == "A":
#         characterList += string.ascii_lowercase
#     elif choice == "B":
#         characterList += string.ascii_uppercase
#     elif choice == "C":
#         characterList += string.digits
#     elif choice == "D":
#         characterList += string.punctuation
#     elif choice == "E":
#         if characterList == "":
#             print("At least choose one set.")
#             continue
#         break
#     else:
#         print("Invalid input.")
#
# password = []
#
# for i in range(length):
#     randomchar = random.choice(characterList)
#
#     password.append(randomchar)
#
# print("The random password is " + "".join(password))

#SECOND EXAMPLE:
# import random
# import string
#
# length = int(input("How long do you want your password?> "))
# print("""Choose characters from these sets (type all that apply, e.g., 'ACD'):
#     A. Lowercase Letters
#     B. Uppercase Letters
#     C. Digits
#     D. Punctuations""")
#
# # 1. Get all choices at once
# choices = input("Enter your choices: ").upper()
#
# characterList = ""
#
# # 2. Loop through the string the user typed
# for char in choices:
#     if char == "A":
#         characterList += string.ascii_lowercase
#     elif char == "B":
#         characterList += string.ascii_uppercase
#     elif char == "C":
#         characterList += string.digits
#     elif char == "D":
#         characterList += string.punctuation
#
# # 3. Check if they actually picked something
# if characterList == "":
#     print("Error: You didn't pick any valid sets! Defaulting to Lowercase.")
#     characterList = string.ascii_lowercase
#
# # --- Generate Password ---
# password = "".join(random.choice(characterList) for i in range(length))
#
# print("The random password is: " + password)

