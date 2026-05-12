print("""This is a project for a simple ATM simulator.""")

balance = 10000

while True:
    print("""SCREEN MENU:\n1. Check Balance    2. Withdraw Cash\n3. Deposit  4. Exit""")

    user_action = input("Choose your transaction: ")

    if user_action == "1":
        print(f"This is your available balance, {balance}.")
    elif user_action == "2":
        amount = int(input("Enter amount to withdraw: "))
        if amount <= balance:
            #balance -= amount
            balance = balance - amount
            print(f"This is your available balance, {balance}.")
        else:
            print(f"Invalid transaction.\nYour current balance is {balance}.")
    elif user_action == "3":
        deposit = int(input("How much would you like to deposit? "))
        balance += deposit
        if user_action == "3":
            print(f"Your current balance is {balance}")
    elif user_action == "4":
        print("You've canceled your last transaction.")
        break
    else:
        print(f"Invalid transaction. Choose your transaction from the SCREEN MENU.")
