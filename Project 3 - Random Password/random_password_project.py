import random
import string

print("===== Random Password Generator =====")

while True:
    try:
        pass_len = int(input("Enter password length: "))

        if pass_len <= 0:
            print("Password length must be greater than 0.")
            continue

        chars = ""

        if input("Include Uppercase Letters? (Y/N): ").upper() == "Y":
            chars += string.ascii_uppercase

        if input("Include Lowercase Letters? (Y/N): ").upper() == "Y":
            chars += string.ascii_lowercase

        if input("Include Numbers? (Y/N): ").upper() == "Y":
            chars += string.digits

        if input("Include Special Characters? (Y/N): ").upper() == "Y":
            chars += string.punctuation

        if chars == "":
            print("You must select at least one character type!")
            continue

        password = ""

        for i in range(pass_len):
            password += random.choice(chars)

        print("\nGenerated Password:", password)

        if pass_len < 8:
            print("Password Strength: Weak")
        elif pass_len < 12:
            print("Password Strength: Medium")
        else:
            print("Password Strength: Strong")

        again = input("\nGenerate another password? (Y/N): ")
        if again.upper() != "Y":
            print("Thank you for using Password Generator!")
            break

    except ValueError:
        print("Please enter a valid number.")