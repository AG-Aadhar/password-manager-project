import pyperclip

FILE_NAME = "password.txt"

def save_password():
    website = input("Enter the website: ")
    password = input("Enter the password: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{website} <||> {password}\n")

    print("Password saved successfully!")

def get_password():
    website = input("Enter website: ")

    with open(FILE_NAME, "r") as f:
        for line in f: 
            if website in line: # checking website in line(not word by word, here whole line is a string)
                password = line.strip().split("<||>")[1] # strip() removes blank spaces from both ends in a line which also include "\n" like characters and split() break the words amd convert them into list
                pyperclip.copy(password)

                print("Password copied to clipboard!")
                break
        else:
            print("Website not found.")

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