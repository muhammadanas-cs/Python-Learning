
balance = 1000


def check_balance():
    print(f"\nYour current balance is: Rs. {balance}")


def deposit():
    global balance

    amount = float(input("Enter amount to deposit: Rs. "))

    if amount > 0:
        balance += amount
        print(f"Rs. {amount} deposited successfully!")
        print(f"New balance: Rs. {balance}")
    else:
        print("Invalid amount!")


def withdraw():
    global balance

    amount = float(input("Enter amount to withdraw: Rs. "))

    if amount > 0 and amount <= balance:
        balance -= amount
        print(f"Rs. {amount} withdrawn successfully!")
        print(f"Remaining balance: Rs. {balance}")
    else:
        print("Invalid amount or insufficient balance!")


# Main Program

while True:
    print("\n===== ATM MACHINE =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        check_balance()

    elif choice == "2":
        deposit()

    elif choice == "3":
        withdraw()

    elif choice == "4":
        print("Thank you for using our ATM!")
        break

    else:
        print("Invalid choice! Please try again.")
