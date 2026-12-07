
# ATM Machine - Version 4 (Level 3)

import json
from datetime import date, datetime


# (1) Admin login details (demo credentials)
ADMIN_ID = "admin"
ADMIN_PIN = "9999"

DAILY_LIMIT = 20000.00
current_account = None


# (2) Default account data
def default_accounts():

    return {
        "1001": {
            "name": "Ali Khan",
            "pin": "1234",
            "balance": 1000.00,
            "transactions": [],
            "daily_withdrawn": 0.00,
            "last_withdrawal_date": str(date.today())
        },

        "1002": {
            "name": "Ahmed Raza",
            "pin": "5678",
            "balance": 5000.00,
            "transactions": [],
            "daily_withdrawn": 0.00,
            "last_withdrawal_date": str(date.today())
        }
    }


# (3) Function to save account data in JSON file
def save_accounts(accounts):

    with open("accounts.json", "w") as file:

        # Convert Python dictionary into JSON and save it
        json.dump(accounts, file, indent=4)


# (4) Function to load account data from JSON file
def load_accounts():

    try:
        with open("accounts.json", "r") as file:

            # Read JSON data and convert it into a Python dictionary
            accounts = json.load(file)

            return accounts

    except FileNotFoundError:

        # Create default accounts if the JSON file does not exist
        accounts = default_accounts()

        save_accounts(accounts)

        return accounts

    except json.JSONDecodeError:

        print("Warning: accounts.json is empty or corrupted.")
        print("Loading default account data.")

        accounts = default_accounts()
        save_accounts(accounts)

        return accounts


# (5) Load account information when the program starts
accounts = load_accounts()


# (6) Function to check account balance
def check_balance():

    account = accounts[current_account]

    print(f"\nAccount Holder: {account['name']}")
    print(f"Current Balance: Rs. {account['balance']:,.2f}")


# (7) Function to take and validate a monetary amount
def get_amount(message):

    while True:
        try:
            amount = float(input(message))

            if amount > 0:
                return amount

            else:
                print("Amount must be greater than zero!")

        except ValueError:
            print("Invalid input! Please enter a valid amount.")


# (8) Function to confirm a transaction
def confirm_transaction():

    confirm = input("Do you want to proceed? (yes/no): ").lower()

    if confirm == "yes":
        return True

    else:
        return False


# (9) Function to record a transaction
def record_transaction(transaction):

    account = accounts[current_account]

    # Add date and time to each transaction
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    transaction_record = f"{timestamp} - {transaction}"

    # Add transaction to the customer's history
    account["transactions"].append(transaction_record)

    # Save updated account data in JSON
    save_accounts(accounts)


# (10) Function to deposit money
def deposit():

    account = accounts[current_account]

    amount = get_amount("Enter amount to deposit: Rs. ")

    if confirm_transaction():

        account["balance"] += amount

        transaction = f"Deposit: Rs. {amount:,.2f}"
        record_transaction(transaction)

        print(f"\nRs. {amount:,.2f} deposited successfully!")
        print(f"New Balance: Rs. {account['balance']:,.2f}")

    else:
        print("Deposit cancelled!")


# (11) Function to reset the daily withdrawal amount
def reset_daily_limit(account):

    today = str(date.today())

    # Reset the withdrawal amount when a new day starts
    if account["last_withdrawal_date"] != today:

        account["daily_withdrawn"] = 0.00
        account["last_withdrawal_date"] = today


# (12) Function to withdraw money
def withdraw():

    account = accounts[current_account]

    reset_daily_limit(account)

    amount = get_amount("Enter amount to withdraw: Rs. ")

    remaining_limit = DAILY_LIMIT - account["daily_withdrawn"]

    # Check account balance and remaining daily limit
    if amount > account["balance"]:

        print("Insufficient balance!")

    elif amount > remaining_limit:

        print("Daily withdrawal limit exceeded!")
        print(f"Remaining daily limit: Rs. {remaining_limit:,.2f}")

    else:

        if confirm_transaction():

            account["balance"] -= amount
            account["daily_withdrawn"] += amount

            transaction = f"Withdrawal: Rs. {amount:,.2f}"
            record_transaction(transaction)

            print(f"\nRs. {amount:,.2f} withdrawn successfully!")
            print(f"Remaining Balance: Rs. {account['balance']:,.2f}")
            print(f"Daily Limit Remaining: Rs. {DAILY_LIMIT - account['daily_withdrawn']:,.2f}")

        else:
            print("Withdrawal cancelled!")


# (13) Function to display the last 5 transactions
def mini_statement():

    account = accounts[current_account]

    print("\n========== MINI STATEMENT ==========")
    print(f"Account Holder: {account['name']}")

    transactions = account["transactions"]

    if len(transactions) == 0:

        print("No transactions found.")

    else:

        # Get the last 5 transactions
        recent_transactions = transactions[-5:]

        # Display newest transaction first
        for transaction in reversed(recent_transactions):
            print(transaction)

    print("====================================")


# (14) Function to display complete transaction history
def transaction_history():

    account = accounts[current_account]

    print("\n======= TRANSACTION HISTORY =======")

    transactions = account["transactions"]

    if len(transactions) == 0:

        print("No transactions found.")

    else:

        for transaction in transactions:
            print(transaction)

    print("===================================")


# (15) Function to change account PIN
def change_pin():

    account = accounts[current_account]

    current_pin = input("Enter your current PIN: ")

    if current_pin == account["pin"]:

        new_pin = input("Enter your new 4-digit PIN: ")

        if len(new_pin) == 4 and new_pin.isdigit():

            confirm_pin = input("Confirm your new PIN: ")

            if new_pin == confirm_pin:

                account["pin"] = new_pin

                # Save the updated PIN in JSON
                save_accounts(accounts)

                print("PIN changed successfully!")

            else:
                print("PIN confirmation does not match!")

        else:
            print("PIN must contain exactly 4 digits!")

    else:
        print("Incorrect current PIN!")


# (16) Admin panel - Display all customer accounts
def admin_view_accounts():

    print("\n========== CUSTOMER ACCOUNTS ==========")

    for account_number, account in accounts.items():

        print(f"\nAccount Number: {account_number}")
        print(f"Account Holder: {account['name']}")
        print(f"Balance: Rs. {account['balance']:,.2f}")
        print(f"Daily Withdrawn: Rs. {account['daily_withdrawn']:,.2f}")

    print("\n========================================")


# (17) Admin panel - Display customer transaction records
def admin_view_transactions():

    print("\n======= CUSTOMER TRANSACTION RECORDS =======")

    for account_number, account in accounts.items():

        print(f"\nAccount Number: {account_number}")
        print(f"Account Holder: {account['name']}")

        if len(account["transactions"]) == 0:

            print("No transactions found.")

        else:

            for transaction in account["transactions"]:
                print(transaction)

    print("\n============================================")


# (18) Admin panel menu
def admin_panel():

    while True:

        print("\n========== ADMIN PANEL ==========")
        print("1. View All Customer Accounts")
        print("2. View All Transaction Records")
        print("3. Exit Admin Panel")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            admin_view_accounts()

        elif choice == "2":
            admin_view_transactions()

        elif choice == "3":
            print("Exiting Admin Panel...")
            break

        else:
            print("Invalid choice! Select between 1 and 3.")


# (19) Main Program - Login Authentication

print("========== WELCOME TO ATM ==========")

attempts = 3
logged_in = False
admin_logged_in = False

# Allow a maximum of 3 login attempts
while attempts > 0:

    account_number = input("\nEnter account number / admin ID: ")
    entered_pin = input("Enter your PIN: ")

    # Check for admin login
    if account_number == ADMIN_ID and entered_pin == ADMIN_PIN:

        admin_logged_in = True
        print("\nAdmin login successful!")
        break

    # Check for customer login
    elif account_number in accounts and entered_pin == accounts[account_number]["pin"]:

        current_account = account_number
        logged_in = True

        print(f"\nWelcome, {accounts[current_account]['name']}!")
        break

    else:

        attempts -= 1
        print(f"Incorrect account number or PIN! Attempts remaining: {attempts}")


# (20) Open the correct menu based on login
if admin_logged_in:

    admin_panel()

elif logged_in:

    while True:

        print("\n========== ATM MACHINE ==========")
        print(f"Welcome, {accounts[current_account]['name']}")

        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Mini Statement")
        print("5. Transaction History")
        print("6. Change PIN")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            check_balance()

        elif choice == "2":
            deposit()

        elif choice == "3":
            withdraw()

        elif choice == "4":
            mini_statement()

        elif choice == "5":
            transaction_history()

        elif choice == "6":
            change_pin()

        elif choice == "7":
            print(f"\nThank you, {accounts[current_account]['name']}!")
            print("Thank you for using our ATM!")
            break

        else:
            print("Invalid choice! Please select between 1 and 7.")

else:

    print("\nToo many incorrect attempts. Access denied!")
