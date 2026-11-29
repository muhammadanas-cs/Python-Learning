# 🔐 Random Password Generator & Strength Checker – Python Project

## 💡 Project Overview

This is a beginner-friendly, command-line Python security project that generates cryptographically secure random passwords based on user-selected character sets and lengths, and evaluates the generated password's strength (`Weak`, `Medium`, or `Strong`).

## 🎯 Aim

The aim of this project is to build a secure password generator in Python while practicing modular functions, built-in libraries (`secrets` and `string`), generator expressions with `any()`, and exception handling.

## ⚙️ Features

1. **Customizable Character Sets:** Choose from 4 distinct password formats:
   * Letters Only (`A-Z`, `a-z`)
   * Numbers Only (`0-9`)
   * Letters + Special Characters
   * Full Mix (Letters + Numbers + Special Characters)
2. **Cryptographically Secure Generation:** Uses Python's `secrets` module rather than `random` to generate unpredictable passwords suitable for security use.
3. **Minimum Length Enforcement:** Ensures passwords are at least 4 characters long.
4. **Built-in Strength Analyzer:** Evaluates the generated password based on length and character variety, categorizing it as **Strong**, **Medium**, or **Weak**.
5. **Input Validation:** Handles invalid menu choices and non-numeric inputs gracefully using `try-except`.

## 🛠️ Technologies Used

* **Language:** Python 3
* **Built-in Modules:** `secrets`, `string`
* **Environment:** VS Code / Any Python IDE

## 🔑 Key Concepts Used

* **`secrets` Module (`secrets.choice()`):** Securely selects random characters from a given pool.
* **`string` Module:** Provides ready-to-use character constants (`ascii_letters`, `ascii_lowercase`, `ascii_uppercase`, `digits`, `punctuation`).
* **Modular Functions (`def`):** Separates password creation (`generate_password()`) from strength evaluation (`check_strength()`).
* **Generator Expressions & `any()`:** Checks if the password contains at least one lowercase letter, uppercase letter, digit, or special symbol.
* **Boolean Summation (`sum()`):** Counts how many distinct character categories appear in the password (`True` evaluates to `1`, `False` to `0`).
* **Conditional Statements (`if-elif-else`):** Maps user menu choices to character pools and classifies password strength.
* **Exception Handling (`try-except ValueError`):** Prevents crashes when non-integer values are entered.

## 📚 What I Learned

* Why `secrets` is preferred over `random` for generating passwords and security tokens.
* How to use Python's `string` constants instead of manually typing out alphabets and symbols.
* How to combine `any()` and `sum()` to cleanly evaluate multiple boolean conditions.
* How to structure a program into clean, single-purpose functions.

## 🚀 How to Run

1. Make sure you have **Python 3** installed on your system.
2. Save the code as `password_generator.py` (or download it from the repository).
3. Open a terminal in the project folder and run:

   ```bash
   python password_generator.py
   ```