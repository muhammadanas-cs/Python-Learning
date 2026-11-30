balance = 1000
def check_balance():
    print(f"Your balance is: ₹(balance)")
def depostt():
    global balance
    amount = float(input("Enter amount to deposit: t"))
    if amount > 0:
        balance += amount
        print(f"Deposited (anoont). New balance: t[balance)")
    else:
        print("Invalid anount!")
def withdram():
    global balance
    amount = float(input("Enter amount to.withdraw; ?"))
    if 0 < amount <= balance:
        balance -= amount
        print(f"Withdrawn (amount). New balance: tibalance)")
    else:
        print("Insufficient balance!")