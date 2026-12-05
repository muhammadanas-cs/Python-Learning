
# ATM Machine - Version 3 

from datetime import date

# (1) Store multiple accounts using a nested dictionary
accounts = {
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

DAILY_LIMIT = 20000.00
current_account = None


# (2) Function to check account balance
def check_balance():
    account = accounts[current_account]

    print(f"\nAccount Holder: {account['name']}")
    print(f"Current Balance: Rs. {account['balance']:,.2f}")


# (3) Function to take and validate a monetary amount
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


# (4) Function to confirm a transaction
def confirm_transaction():
    confirm = input("Do you want to proceed? (yes/no): ").lower()

    if confirm == "yes":
        return True
    else:
        return False


# (5) Function to record a transaction
def record_transaction(transaction):
    account = accounts[current_account]

    # Add the new transaction to the transaction history
    account["transactions"].append(transaction)


# (6) Function to deposit money
def deposit():
    account = accounts[current_account]

    amount = get_amount("Enter amount to deposit: Rs. ")

    if confirm_transaction():
        account["balance"] += amount

        # Record the deposit in transaction history
        transaction = f"Deposit: Rs. {amount:,.2f}"
        record_transaction(transaction)

        print(f"\nRs. {amount:,.2f} deposited successfully!")
        print(f"New Balance: Rs. {account['balance']:,.2f}")

    else:
        print("Deposit cancelled!")


# (7) Function to reset the daily withdrawal amount
def reset_daily_limit(account):

    today = str(date.today())

    # Reset the daily withdrawal total when a new day starts
    if account["last_withdrawal_date"] != today:
        account["daily_withdrawn"] = 0.00
        account["last_withdrawal_date"] = today


# (8) Function to withdraw money
def withdraw():
    account = accounts[current_account]

    # Check whether a new day has started
    reset_daily_limit(account)

    amount = get_amount("Enter amount to withdraw: Rs. ")

    remaining_limit = DAILY_LIMIT - account["daily_withdrawn"]

    # Check account balance and remaining daily limit
    if amount > account["balance"]:
        print("Insufficient balance!")

    elif amount > remaining_limit:
        print(f"Daily withdrawal limit exceeded!")
        print(f"Remaining daily limit: Rs. {remaining_limit:,.2f}")

    else:
        if confirm_transaction():

            account["balance"] -= amount
            account["daily_withdrawn"] += amount

            # Record the withdrawal in transaction history
            transaction = f"Withdrawal: Rs. {amount:,.2f}"
            record_transaction(transaction)

            print(f"\nRs. {amount:,.2f} withdrawn successfully!")
            print(f"Remaining Balance: Rs. {account['balance']:,.2f}")
            print(f"Daily Limit Remaining: Rs. {DAILY_LIMIT - account['daily_withdrawn']:,.2f}")

        else:
            print("Withdrawal cancelled!")


# (9) Function to display the last 5 transactions
def mini_statement():
    account = accounts[current_account]

    print("\n========== MINI STATEMENT ==========")
    print(f"Account Holder: {account['name']}")

    transactions = account["transactions"]

    if len(transactions) == 0:
        print("No transactions found.")

    else:
        # Get the last 5 transactions from the list
        recent_transactions = transactions[-5:]

        # Display the newest transaction first
        for transaction in reversed(recent_transactions):
            print(transaction)

    print("====================================")


# (10) Function to display complete transaction history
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


# (11) Function to change account PIN
def change_pin():
    account = accounts[current_account]

    current_pin = input("Enter your current PIN: ")

    # Verify the current PIN
    if current_pin == account["pin"]:

        new_pin = input("Enter your new 4-digit PIN: ")

        # Check whether the new PIN contains exactly 4 digits
        if len(new_pin) == 4 and new_pin.isdigit():

            confirm_pin = input("Confirm your new PIN: ")

            if new_pin == confirm_pin:
                account["pin"] = new_pin
                print("PIN changed successfully!")

            else:
                print("PIN confirmation does not match!")

        else:
            print("PIN must contain exactly 4 digits!")

    else:
        print("Incorrect current PIN!")


# (12) Main Program - Account Authentication

print("========== WELCOME TO ATM ==========")

attempts = 3
logged_in = False

# Allow the user a maximum of 3 login attempts
while attempts > 0:

    account_number = input("\nEnter your account number: ")
    entered_pin = input("Enter your 4-digit PIN: ")

    # Check whether the account exists and PIN is correct
    if account_number in accounts and entered_pin == accounts[account_number]["pin"]:

        current_account = account_number
        logged_in = True

        print(f"\nWelcome, {accounts[current_account]['name']}!")
        break

    else:
        attempts -= 1
        print(f"Incorrect account number or PIN! Attempts remaining: {attempts}")


# (13) Main ATM Menu
if logged_in:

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
