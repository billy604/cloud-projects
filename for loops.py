#
# friends = ["Opaw","Raffy","Dizon"]
#
# for index in range(3):
#     if index == 0:
#         print("First Iteration")
#     else:
#         print("Not First Iteration.")
#
# #DATA
#
# data_coming_in = "76,68940$98%/56,90^64352+423"
#
# separators = ""
#
# for character in data_coming_in:
#     if not character.isnumeric():
#         separators += character  #separators = separators + characters
#
# print(separators)
#
# #CALENDAR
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
# #MULTIPLICATION TABLE
#
# for base in range(1,11):
#     for multiplier in range(1,11):
#         print(f"{base} x {multiplier} = {base * multiplier}")
#     print("-" * 20)
#
# #using CONTINUE in FOR loops
#
# car_list = ("Ford", "Volvo", "BMW")
#
# for car in car_list:
#     # if car != "Ford":
#     #     print(f"I love to drive my {car}")
#     if car == "Ford": #another way to code; you add a CONTINUE after the condition
#         continue
#     print(f"I love to drive my {car}")
#
# #using BREAK in FOR loops
#
car_list = ["Ford", "Volkswagen", "Honda", "BMW", "Toyota", "BYD", "Ferrari"]

print(len(car_list))

car_to_drive = "KIA"
car_index = None

if car_to_drive in car_list:
    car_index = car_list.index(car_to_drive)

# for index in range(len(car_list)):
#     if car_list[index] == car_to_drive:
#         car_index = index
#         break

if car_index is not None:
    print(f"Your {car_to_drive} is in the {car_index}th position")
else:
    print(f"Sorry we couldn\'t find your {car_to_drive}")
# # for car in car_list:
# #     if car == "Ford":
# #         break
# #     print(f"I love my {car}.")
