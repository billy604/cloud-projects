# #testing CALCULATOR
#
# import math
#
# op = input ("enter the operation: ")
#
# def raise_to_power(base_num, exponent_num):
#     result = 1
#     for index in range(exponent_num):
#         result = result * base_num
#     if op == "pow":
#         num1 = float(input("This is your base number: "))
#         num2 = float(input("This is your exponent: "))
#         print("This is your answer, result")
#
#     return result
# def square_root(num):
#     return math.sqrt(num)
# if op == "root":
#     num = float(input("What's your number? "))
#     result = math.sqrt(num)
#     print("This is the square root of ", result)
# else:
#     print()
#
#
# #testing for CALENDAR
#
# from month_dictionaries import monthConversions
#
# for month_name in monthConversions.values():
#     print(f"Month: {month_name}")
#     for week in range(1,5):
#         print(f"Week: {week}")
#         for days in range(1,8):
#             print(f"\tDay: {days}")
#         print("-" * 30)
#
#
# #testing MULTIPLICATION TABLE
#
# for base in range(1,11):
#     for multiplier in range(1,11):
#         print(f"{base} x {multiplier} = {base * multiplier}")
#     print("-" * 20)
import os
#testing LISTS

# car_list = ["bmw", "honda", "ford", "audi", "ferrari"]
#
# for car in car_list:
#     if car != "ford":
#         print(f"I love my {car}. ")

# import os
# from dotenv import load_dotenv
#
# # 1. Load the variables from your .env file into memory
# load_dotenv()
#
# # 2. Grab the email from the .env file
# sender_email = os.getenv("EMAIL_USER")
#
# # 3. Print it to prove it works
# if sender_email:
#     print(f"Successfully loaded email: {sender_email}")
# else:
#     print("Failed to load email. Check your .env file formatting!")

# import smtplib
# from sample_dictionaries import sample_emails
# from dotenv import load_dotenv
#
# load_dotenv()
#
# recipients = [sample_emails] #emails we imported from our dictionaries
# sender_email_id = os.getenv("EMAIL_USER")
# sender_email_id_password = os.getenv("EMAIL_PASSWORD")
#
# for dest in recipients:
#     s = smtplib.SMTP('smtp.gmail.com', 587)
#     s.starttls()
#     s.login("sender_email_id", "sender_email_id_password")
#     message = "Message_you_need_to_send"
#     s.sendmail("sender_email_id", dest, message)
#     s.quit()

# random question generator
# where to get the answers
# score counter








