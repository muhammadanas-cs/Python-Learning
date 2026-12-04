# 🏧 ATM Machine Simulation – Python Project

## 💡 Project Overview

This is a beginner-friendly, menu-driven command-line Python project that simulates core banking operations of an ATM machine. It features PIN-based authentication with an attempt limit, balance inquiries, deposits, withdrawals, transaction confirmations, and secure PIN updates.

> **Note:** Account balance (default `Rs. 1000.00`) and PIN (default `1234`) are stored in memory during runtime, so changes reset once the program exits.

## 🎯 Aim

The aim of this project is to build a realistic ATM simulation in Python to practice modular function design, global variable scope, input validation, authentication loops, and string verification methods.

## ⚙️ Features

1. **PIN Authentication:** Protects account access with a 4-digit PIN and locks access after `3` failed login attempts.

2. **Check Balance:** Displays the current account balance formatted to two decimal places (`Rs. XXXX.XX`).

3. **Deposit Money:** Validates positive deposit amounts, asks for user confirmation, and updates the balance.

4. **Withdraw Money:** Checks for sufficient funds, confirms the transaction, and deducts the withdrawn amount.

5. **Change PIN:** Verifies the existing PIN, ensures the new PIN is strictly 4 digits (`isdigit()`), and requires confirmation before updating.

6. **Transaction Confirmation:** Prompts the user (`yes/no`) before finalizing deposits or withdrawals to prevent accidental transactions.

## 🛠️ Technologies Used

* **Language:** Python 3

* **Environment:** VS Code / Any Python IDE

## 🔑 Key Concepts Used

* **Modular Functions (`def`):** Separates logic into clean, reusable functions (`check_balance()`, `get_amount()`, `confirm_transaction()`, `deposit()`, `withdraw()`, `change_pin()`).

* **Global Scope (`global` keyword):** Modifies the global `balance` and `pin` variables safely from inside functions.

* **Authentication & Menu Loops (`while`):** Controls the 3-attempt login counter and keeps the main ATM menu running until the user exits.

* **Exception Handling (`try-except ValueError`):** Ensures invalid numeric entries do not crash the program during transactions.

* **String Validation Methods (`.isdigit()`, `.lower()`):** Verifies that a new PIN contains only numeric digits and makes confirmation checks case-insensitive.

* **Conditional Logic (`if-elif-else`):** Handles menu routing, balance sufficiency checks, and PIN verification.

* **Formatted Output (`f-strings`):** Formats currency cleanly to two decimal places (`:.2f`).

## 📚 What I Learned

* How to structure a multi-feature application using helper functions (like `get_amount()` and `confirm_transaction()`) to avoid repeating code.

* How and when to use the `global` keyword in Python functions.

* How to implement attempt-limited authentication loops.

* How to validate numeric strings using `.isdigit()` and `len()`.

## 🚀 How to Run

1. Make sure you have **Python 3** installed on your system.

2. Download or clone `ATM.py`.

3. Open a terminal in the project folder and run:

   ```
   python ATM.py
   
   ```

4. Use the default PIN **`1234`** when prompted to log in.