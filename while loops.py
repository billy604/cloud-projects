#NOTE: This is the Structure of a WHILE loop
        #WHILE a certain condition is TRUE
            #do some stuff
            #code to execute

#simple WHILE loop

# j = 1
#
# while j < 45:
#     print(f"j = {j}")
#     j += 2

#Pizza example

available_toppings = ["pepperoni", "meat balls", "cheese", "pineapple"]
topping_choice = ""

main_display = ",".join(available_toppings)

while topping_choice not in available_toppings:
    topping_choice = input("Which topping would you like? ").strip().casefold()
    if topping_choice not in available_toppings:
        print(f"Sorry, your {topping_choice} is not on the Menu.")
        print(f"Our available toppings are: {main_display}")
    else:
        print(f"Yes, {topping_choice} it is.")

