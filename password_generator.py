import secrets
import string

length_text = input("How many characters? (8 to 64): ").strip()

if length_text.isascii() and length_text.isdecimal():
    length = int(length_text)

    if 8 <= length <= 64:
        characters = string.ascii_letters + string.digits + "!@#$%&*?"
        password = ""

        for number in range(length):
            password = password + secrets.choice(characters)

        print("Your password:", password)
    else:
        print("Please enter a number from 8 to 64.")
else:
    print("Please enter a whole number using digits 0 to 9.")
