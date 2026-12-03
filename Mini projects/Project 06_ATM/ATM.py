# ATM Machine - Version 2

# Initial account details
balance = 1000.00
pin = "1234"


# Function to check account balance
def check_balance():
    print(f"\nYour current balance is: Rs. {balance:.2f}")


# Function to take and validate a monetary amount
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


# Function to confirm a transaction
def confirm_transaction():

    confirm = input("Do you want to proceed? (yes/no): ").lower()

    if confirm == "yes":
        return True
    else:
        return False


# Function to deposit money
def deposit():
    global balance # global Allows us to modify the global balance variable inside this function instead of creating a local variable.

    amount = get_amount("Enter amount to deposit: Rs. ")

    # Ask for confirmation before depositing
    if confirm_transaction():
        balance += amount #shorthand for balance = balance + amount

        print(f"\nRs. {amount:.2f} deposited successfully!")
        print(f"New balance: Rs. {balance:.2f}")

    else:
        print("Deposit cancelled!")


# Function to withdraw money
def withdraw():
    global balance

    amount = get_amount("Enter amount to withdraw: Rs. ")

    # Check whether sufficient balance is available
    if amount <= balance:

        # Ask for confirmation before withdrawing
        if confirm_transaction():
            balance -= amount

            print(f"\nRs. {amount:.2f} withdrawn successfully!")
            print(f"Remaining balance: Rs. {balance:.2f}")

        else:
            print("Withdrawal cancelled!")

    else:
        print("Insufficient balance!")


# Function to change account PIN
def change_pin():
    global pin #global Allows us to update the original PIN variable outside this function.

    current_pin = input("Enter your current PIN: ")

    # Verify the current PIN
    if current_pin == pin:

        new_pin = input("Enter your new 4-digit PIN: ")

        # Check whether new PIN contains exactly 4 digits
        if len(new_pin) == 4 and new_pin.isdigit():

            confirm_pin = input("Confirm your new PIN: ")

            if new_pin == confirm_pin:
                pin = new_pin
                print("PIN changed successfully!")

            else:
                print("PIN confirmation does not match!")

        else:
            print("PIN must contain exactly 4 digits!")

    else:
        print("Incorrect current PIN!")


# Main Program - PIN Authentication

print("===== WELCOME TO ATM =====")

attempts = 3

# Allow the user a maximum of 3 PIN attempts
while attempts > 0:

    entered_pin = input("Enter your 4-digit PIN: ")

    if entered_pin == pin:
        print("\nLogin successful!")
        break

    else:
        attempts -= 1
        print(f"Incorrect PIN! Attempts remaining: {attempts}")


# Continue only if the correct PIN was entered
if entered_pin == pin:

    # Main ATM Menu
    while True:

        print("\n========== ATM MACHINE ==========")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Change PIN")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            check_balance()

        elif choice == "2":
            deposit()

        elif choice == "3":
            withdraw()

        elif choice == "4":
            change_pin()

        elif choice == "5":
            print("\nThank you for using our ATM!")
            break

        else:
            print("Invalid choice! Please select between 1 and 5.")

else:
    print("\nToo many incorrect attempts. Access denied!")
