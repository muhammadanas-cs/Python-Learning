# 🏧 ATM Machine Simulation with JSON Persistence & Admin Panel (Version 4)

## 💡 Project Overview

An advanced, menu-driven command-line ATM banking system built in Python. Unlike basic memory-only simulations, this version persists all customer balances, PIN updates, and timestamped transaction histories in a local `accounts.json` file. It also features role-based login, routing users either to a **Customer ATM Menu** or a dedicated **Admin Panel**.

## 🎯 Aim

To build a persistent, role-based ATM banking application in Python while practicing JSON file handling (`json.dump` / `json.load`), timestamp formatting (`datetime`), multi-role authentication, date-driven daily withdrawal caps, and modular program architecture.

## ⚙️ Key Features

### 👤 Customer Features
* **🔐 Secure Account Login:** Authenticates using Account Number and 4-digit PIN with a maximum of `3` login attempts.
* **💰 Balance Inquiry:** Displays the account holder's name and current balance formatted cleanly (`Rs. 1,000.00`).
* **📥 Deposit Money:** Validates positive amounts, asks for user confirmation, updates the balance, logs a timestamped record, and saves immediately to `accounts.json`.
* **📤 Withdraw Money & Daily Cap:** Enforces a `Rs. 20,000.00` daily withdrawal limit per account, automatically resetting the limit when a new calendar day begins.
* **🧾 Mini Statement:** Displays the last `5` timestamped transactions in reverse chronological order (newest first).
* **📜 Complete Transaction History:** Lists every deposit and withdrawal recorded for the account.
* **🔑 Persistent PIN Change:** Verifies the old PIN, validates that the new PIN is strictly 4 numeric digits, confirms the match, and saves the updated PIN to `accounts.json`.

### 🛡️ Admin Panel Features
* **🔑 Role-Based Admin Login:** Logging in with Admin credentials (`admin` / `9999`) opens a dedicated Admin Panel.
* **👥 View All Customer Accounts:** Displays account numbers, holder names, current balances, and daily withdrawn totals across all accounts.
* **📂 View All Transaction Records:** Audits the complete timestamped transaction history for every customer in the system.

### 💾 Data Persistence
* **Automatic JSON Storage (`accounts.json`):** Automatically generates default accounts if `accounts.json` is missing or corrupted (`FileNotFoundError`, `json.JSONDecodeError`) and saves every balance update, transaction, and PIN change automatically.

## 🛠️ Technologies & Modules Used

* **Language:** Python 3
* **Built-in Modules:**
  * `json` (for reading and writing persistent account records)
  * `datetime` (`date.today()` for daily limit resets and `datetime.now().strftime()` for transaction timestamps)
* **IDE / Environment:** VS Code / Any Python IDE or Terminal

## 🧠 Core Programming Concepts

| Concept | Implementation in Project |
| :--- | :--- |
| **JSON File Handling** | Uses `json.load()` and `json.dump(..., indent=4)` inside `load_accounts()` and `save_accounts()` for persistent storage. |
| **Exception Handling** | Handles `FileNotFoundError` and `json.JSONDecodeError` during startup, plus `ValueError` during monetary inputs. |
| **Date & Timestamp Formatting** | Uses `str(date.today())` to reset daily withdrawal caps and `strftime("%Y-%m-%d %H:%M:%S")` to timestamp every transaction. |
| **Role-Based Authentication** | Routes logins dynamically between `admin_panel()` and the customer ATM menu based on credentials. |
| **List Slicing & Reversing** | Uses `transactions[-5:]` and `reversed()` to display the 5 most recent transactions newest-first. |
| **Modular Architecture** | Organizes the system into 14 focused functions separating storage, customer operations, and admin auditing. |

## 🚀 Getting Started

### Prerequisites
* Make sure **Python 3** is installed on your machine (no external libraries required).

### Installation & Execution
1. Clone the repository or download `ATM.py`.
2. Open your terminal or command prompt in the project directory.
3. Run the script:
   ```bash
   python ATM.py
   ```
   *(On first run, `accounts.json` will be created automatically in the same folder.)*

### 🔑 Demo Credentials

#### Customer Accounts
| Account Number | Account Holder | PIN | Initial Balance |
| :--- | :--- | :--- | :--- |
| `1001` | Ali Khan | `1234` | `Rs. 1,000.00` |
| `1002` | Ahmed Raza | `5678` | `Rs. 5,000.00` |

#### Admin Account
| Admin ID | Admin PIN | Access Level |
| :--- | :--- | :--- |
| `admin` | `9999` | Full Account & Transaction Audit |

## 📚 What I Learned

* How to persist application state across runs using JSON files (`json.load` and `json.dump`).
* How to handle corrupted or missing data files gracefully using `try-except` blocks.
* How to generate formatted timestamps (`strftime`) and manage daily business rules with `datetime`.
* How to implement role-based access control separating Customer and Admin workflows.