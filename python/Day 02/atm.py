balance = 10000
def main():
    print("=" * 25)
    print("      BANK ATM")
    print("=" * 25)
    choice = int(input("""
1. Check Balance
2. Deposit
3. Withdraw
4. Exit
Choose: """))
    if choice == 1:
        check_balance()
    elif choice == 2:
        deposit()
    elif choice == 3:
        withdraw()
    elif choice == 4:
        print("Thank you for using OpTi Bank!")
    else:
        print("Invalid Choice")

def check_balance():
    print(f"\nCurrent Balance: ₹{balance}")

def deposit():
    global balance
    amount = int(input("Enter amount to deposit: ₹"))
    balance += amount
    print("\nDeposit Successful")
    print(f"Current Balance: ₹{balance}")

def withdraw():
    global balance
    amount = int(input("Enter amount to withdraw: ₹"))

    if amount <= balance:
        balance -= amount
        print("\nWithdrawal Successful")
        print(f"Remaining Balance: ₹{balance}")

    else:
        print("\nInsufficient Balance")

main()