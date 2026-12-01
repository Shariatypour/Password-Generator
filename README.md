# Password Generator

A beginner-friendly Python program that generates a random password using `secrets`.

## Run

Install Python 3, open `password_generator.py` in IDLE, and press F5. You can also run:

```sh
python password_generator.py
```

Enter a length from 8 to 64 using digits 0–9.

## Concepts

- `input()` reads the requested length.
- `if` checks the input and length.
- `int()` converts the input to a number.
- `for` repeats the character selection.
- `secrets.choice()` selects a character from letters, digits, and `!@#$%&*?`.

Each character is selected independently. A generated password may not include every character type. The program displays the password in the terminal.

Only Python's standard library is needed.
