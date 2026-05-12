PASSWORD = "billyjoesilagan"

def greeting():
    print("Welcome. You need authorization to enter.")

def check_password():
    password = input("Please enter your password: ")
    if password == PASSWORD:
        print("Access granted.")
    else:
        print("Your password is incorrect.")

def main():
    greeting()
    check_password()

main()