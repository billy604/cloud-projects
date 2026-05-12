# # #complex expressions using (and)
# #
# temperature = int(input("How hot is your GPU? "))
# #
# # if 20 <= temperature <= 70: #this is the simpler way to write this line
# # # if temperature >= 20 and temperature <= 70:
# #     print("Great! Continue playing your game at 60FPS.")
# # elif temperature >= 70:
# #     print("Oops, you can\'t play game because your temperature is too high.")
# # elif temperature <= 20:
# #     print("Oops, you can\'t play your game because your temperature is too low.")
# # else:
# #     print("")
#
# # print('-'* 50)
#
# #complex expressions using (or)
#
# if temperature > 20 or temperature < 70:
#     print("Great! Continue playing your game at 60FPS.")
# elif temperature >= 70:
#     print("Oops, you can\'t play your game because your temperature is too high.")
# elif temperature <= 20:
#     print("Oops, you can\'t play your game because your temperature is too low.")

#using (in) and (not in) in Conditional Statements

car = "ferrari la ferrari"

car_name = input("What kind of car do you like? ")

if car_name in car:
    print(""+ car_name +" is in " + car +"")
    print("We do have a " + car_name + " ")
else:
    print("Sorry, we don't have a " + car_name +"")

# (not in)

if car_name not in car:
    print("Sorry, we don't have a "+ car_name +"")
else:
    print("We do have a " + car_name +"")

# still (not in) but using string

if "ferrari" not in car_name.casefold():
    print("Sorry, we don't have " + car_name +"")
else:
    print("We do have a " + car_name +"")

