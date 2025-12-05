# ======================================
# Simple ATM System using Python
# ======================================

import time

# --- Step 1: Simulated "database" of accounts ---
accounts = {
    "123456": {"pin": "1234", "balance": 1000.0, "name": "Alice"},
    "654321": {"pin": "4321", "balance": 500.0, "name": "Bob"},
    "111222": {"pin": "0000", "balance": 2000.0, "name": "Charlie"}
}


# --- Step 2: ATM Functions ---

def authenticate(account_num, pin):
    """Check if account number and PIN are valid."""
    if account_num in accounts and accounts[account_num]["pin"] == pin:
        return True
    return False


def check_balance(account_num):
    """Return current balance."""
    return accounts[account_num]["balance"]


def deposit(account_num, amount):
    """Deposit money into account."""
    if amount <= 0:
        print("❌ Invalid deposit amount.")
        return
    accounts[account_num]["balance"] += amount
    print(f"✅ Deposit successful! New balance: ${accounts[account_num]['balance']:.2f}")


def withdraw(account_num, amount):
    """Withdraw money from account."""
    if amount <= 0:
        print("❌ Invalid withdrawal amount.")
        return
    if amount > accounts[account_num]["balance"]:
        print("❌ Insufficient funds!")
        return
    accounts[account_num]["balance"] -= amount
    print(f"✅ Please take your cash. New balance: ${accounts[account_num]['balance']:.2f}")


def print_receipt(account_num, transaction_type, amount=0):
    """Print a simple transaction receipt."""
    print("\n------ Transaction Receipt ------")
    print(f"Account: {account_num}")
    print(f"Name: {accounts[account_num]['name']}")
    print(f"Type: {transaction_type}")
    if amount:
        print(f"Amount: ${amount:.2f}")
    print(f"Balance: ${accounts[account_num]['balance']:.2f}")
    print(f"Time: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    print("---------------------------------\n")


# --- Step 3: Main ATM Flow ---

def atm_machine():
    print("=================================")
    print("   💰 WELCOME TO PYTHON ATM 💰")
    print("=================================\n")

    account_num = input("Please insert your card (Enter Account Number): ").strip()

    if account_num not in accounts:
        print("❌ Account not recognized. Exiting...")
        return

    pin = input("Enter your 4-digit PIN: ").strip()

    if not authenticate(account_num, pin):
        print("❌ Invalid PIN. Access Denied!")
        return

    print(f"\n✅ Welcome, {accounts[account_num]['name']}!")

    while True:
        print("\n------ MAIN MENU ------")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Print Receipt")
        print("5. Exit")
        choice = input("Select an option (1-5): ")

        if choice == "1":
            balance = check_balance(account_num)
            print(f"💵 Your current balance is: ${balance:.2f}")

        elif choice == "2":
            try:
                amount = float(input("Enter amount to deposit: $"))
                deposit(account_num, amount)
                print_receipt(account_num, "Deposit", amount)
            except ValueError:
                print("❌ Invalid input!")

        elif choice == "3":
            try:
                amount = float(input("Enter amount to withdraw: $"))
                withdraw(account_num, amount)
                print_receipt(account_num, "Withdrawal", amount)
            except ValueError:
                print("❌ Invalid input!")

        elif choice == "4":
            print_receipt(account_num, "Balance Inquiry")

        elif choice == "5":
            print("\n💳 Please take your card. Thank you for using Python ATM!")
            print("Logging out...")
            time.sleep(2)
            break

        else:
            print("❌ Invalid option! Try again.")


if __name__ == "__main__":
    atm_machine()
    
    