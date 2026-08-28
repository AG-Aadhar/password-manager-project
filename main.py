import pyperclip

FILE_NAME = "password.txt"

def save_password():
    pass

def get_password():
    pass

def main():
    while True:
        print("Password Manager")
        print("1. Save Password")
        print("2. Get Password")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            save_password()
        elif choice == "2":
            get_password()
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

main() 