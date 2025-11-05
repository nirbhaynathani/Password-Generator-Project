# PyPassword Generator

PyPassword Generator is a Python program that helps you generate strong, random passwords. Passwords are an essential part of online security, and this project allows users to create secure passwords with a mix of **letters, numbers, and symbols**, fully customizable according to their preferences. This project is beginner-friendly and a great way to practice Python programming and randomization techniques.

---

## Features

- Generate passwords containing:
  - **Letters** (uppercase and lowercase)
  - **Numbers**
  - **Symbols**
- Fully customizable password length.
- Supports **Easy Level** password generation (ordered: letters → symbols → numbers).
- Supports **Hard Level** password generation (shuffled for maximum randomness).
- Beginner-friendly code and easy to understand.

---

## How It Works

The program works in three main steps:

1. **User Input:**  
   The program asks the user how many letters, numbers, and symbols they want in their password.
   ```python
   nr_letters = int(input("How many letters would you like in your password?\n"))
   nr_symbols = int(input("How many symbols would you like?\n"))
   nr_numbers = int(input("How many numbers would you like?\n"))
2. Password Generation:

For Easy Level, characters are added in order: letters first, then symbols, and then numbers.

For Hard Level, all chosen characters are added to a list, shuffled randomly using random.shuffle(), and then converted into a string.

3. Output:
The final password is displayed to the user.

print(f"Your password is: {password}")
