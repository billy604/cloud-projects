#SIMPLE PASSWORD MANAGER
# master_pwd = input("What is the master password? ")

# while True:
#     print("Please choose one of the following options:")
#     print("1. Add a new password")
#     print("2. View existing passwords")
#     print("3. Exit")

#     option = input("Enter your choice (1, 2, or 3): ")

#     if option == "1":
#         website = input("Enter the website for which you want to save the password: ")
#         username = input("Enter the username for this website: ")
#         password = input("Enter the password for this website: ")
#         with open("passwords.txt", "a") as f:
#             f.write(f"{website} | {username} | {password}\n")
#         print("Password saved successfully!")

#     elif option == "2":
#         with open("passwords.txt", "r") as f:
#             passwords = f.readlines()
#             if passwords:
#                 print("\nSaved Passwords:")
#                 for pwd in passwords:
#                     print(pwd.strip())
#             else:
#                 print("No passwords saved yet.")

#     elif option == "3":
#         print("Exiting the password manager. Goodbye!")
#         break

#     else:
#         print("Invalid option. Please try again.")

#WITH THE USE OF FUNCTION AND ADDITIONAL INCRIPTION
from cryptography.fernet import Fernet

'''
def write_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)'''


def load_key():
    file = open("key.key", "rb")
    key = file.read()
    file.close()
    return key


key = load_key()
fer = Fernet(key)


def view():
    with open('passwords.txt', 'r') as f:
        for line in f.readlines():
            data = line.rstrip()
            user, passw = data.split("|")
            print("User:", user, "| Password:",
                  fer.decrypt(passw.encode()).decode())


def add():
    name = input('Account Name: ')
    pwd = input("Password: ")

    with open('passwords.txt', 'a') as f:
        f.write(name + "|" + fer.encrypt(pwd.encode()).decode() + "\n")


while True:
    mode = input(
        "Would you like to add a new password or view existing ones (view, add), press q to quit? ").lower()
    if mode == "q":
        break

    if mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("Invalid mode.")
        continue