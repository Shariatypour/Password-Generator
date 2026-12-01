# Password Generator

A beginner-friendly Python password generator using `secrets` and basic loops.

## Web version

`app.py` provides a simple Streamlit interface: choose a length from 8 to 64 and click **Generate password**.

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

To publish on Streamlit Community Cloud, select this repository, branch `main`, and main file `app.py`. The live demo link will be added after deployment is verified.

## IDLE / terminal version

Open `password_generator.py` in IDLE and press F5, or run:

```sh
python password_generator.py
```

Enter a length from 8 to 64 using digits 0–9. This version only needs Python's standard library.

## Concepts

- `input()` reads input in the terminal version.
- `if` checks conditions.
- `int()` converts text to a number.
- `for` repeats character selection.
- `secrets.choice()` selects from letters, digits, and `!@#$%&*?`.
- Streamlit's `slider`, `button`, and `code` provide the web interface.

Each character is selected independently, so a password may not include every character type. The app does not explicitly save or log generated passwords. In the hosted web version, Python runs on the hosting server. This is a learning demo.
