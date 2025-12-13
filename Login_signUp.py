import utils.session
import os

# File to store user accounts
FILE_NAME = "users.txt"

# Create file if it doesn't exist
if not os.path.exists(FILE_NAME):
    open(FILE_NAME, "w").close()

def signup():
    print("\n--- SIGN UP ---")
    username = input("Enter username: ")
    password = input("Enter password: ")

    # Check if username already exists
    with open(FILE_NAME, "r") as file:
        for line in file:
            saved_user, saved_pass = line.strip().split(",")
            if saved_user == username:
                print("❌ Username already taken. Try a different one.")
                return

    # Save new user
    with open(FILE_NAME, "a") as file:
        file.write(f"{username},{password}\n")

    print("✅ Account created successfully!")

def login():
    print("\n--- LOGIN ---")
    username = input("Enter username: ")
    password = input("Enter password: ")

    with open(FILE_NAME, "r") as file:
        for line in file:
            saved_user, saved_pass = line.strip().split(",")
            if saved_user == username and saved_pass == password:
                print("✅ Login successful! Welcome,", username)
                return

    print("❌ Incorrect username or password")

def main():
    while True:
        print("\n--------------------------")
        print("1. Sign Up")
        print("2. Login")
        print("3. Exit")
        print("--------------------------")

        choice = input("Choose any option: ")

        if choice == "1":
            signup()
        elif choice == "2":
            login()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

main()
