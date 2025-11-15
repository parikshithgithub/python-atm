import os

FILENAME = "accounts.txt"

# Create initial file if missing
def init_accounts():
    if not os.path.exists(FILENAME):
        with open(FILENAME, "w") as f:
            f.write("1001,1234,2000.0,False,0\n1002,4321,1500.0,False,0\n")

# Load accounts into a dictionary
def load_accounts():
    accounts = {}
    with open(FILENAME, "r") as f:
        for line in f:
            acc, pin, bal, locked, attempts = line.strip().split(",")
            accounts[acc] = {
                "pin": pin,
                "balance": float(bal),
                "locked": locked == "True",
                "attempts": int(attempts)
            }
    return accounts

# Save accounts to file
def save_accounts(accounts):
    with open(FILENAME, "w") as f:
        for acc in accounts:
            acc_data = accounts[acc]
            f.write(f"{acc},{acc_data['pin']},{acc_data['balance']},{acc_data['locked']},{acc_data['attempts']}\n")

# Register new account
def register_account(accounts):
    print("\n--- Register New Account ---")
    while True:
        acc_num = input("Enter new 4-digit account number: ")
        if acc_num in accounts:
            print("⚠️ Account already exists!")
        elif len(acc_num) == 4 and acc_num.isdigit():
            break
        else:
            print("⚠️ Invalid account number!")

    while True:
        pin = input("Set 4-digit PIN: ")
        if len(pin) == 4 and pin.isdigit():
            break
        else:
            print("⚠️ PIN must be 4 digits!")

    accounts[acc_num] = {"pin": pin, "balance": 0.0, "locked": False, "attempts": 0}
    save_accounts(accounts)
    print(f"✅ Account {acc_num} registered successfully!")

# ATM Operations after login
def atm_menu(account_number, accounts):
    while True:
        print("\n--- ATM MENU ---")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Change PIN")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            print(f"💰 Balance: ₹{accounts[account_number]['balance']:.2f}")

        elif choice == '2':
            amt = float(input("Enter amount to deposit: "))
            if amt > 0:
                accounts[account_number]["balance"] += amt
                print("✅ Amount deposited.")
            else:
                print("⚠️ Invalid amount!")

        elif choice == '3':
            amt = float(input("Enter amount to withdraw: "))
            if 0 < amt <= accounts[account_number]["balance"]:
                accounts[account_number]["balance"] -= amt
                print("✅ Amount withdrawn.")
            else:
                print("⚠️ Insufficient balance!")

        elif choice == '4':
            old_pin = input("Enter current PIN: ")
            if old_pin == accounts[account_number]["pin"]:
                new_pin = input("Enter new 4-digit PIN: ")
                if len(new_pin) == 4 and new_pin.isdigit():
                    accounts[account_number]["pin"] = new_pin
                    print("🔐 PIN changed.")
                else:
                    print("⚠️ Invalid new PIN!")
            else:
                print("❌ Wrong current PIN.")

        elif choice == '5':
            save_accounts(accounts)
            print("👋 Logged out.")
            break

        else:
            print("⚠️ Invalid option.")

# Login Function
def login(accounts):
    print("\n--- Login ---")
    acc_num = input("Enter account number: ")

    if acc_num not in accounts:
        print("❌ Account not found.")
        return

    if accounts[acc_num]["locked"]:
        print("🔒 Account is locked due to 3 failed attempts.")
        return

    pin = input("Enter 4-digit PIN: ")
    if pin == accounts[acc_num]["pin"]:
        print(f"✅ Welcome, Account {acc_num}!")
        accounts[acc_num]["attempts"] = 0
        atm_menu(acc_num, accounts)
    else:
        accounts[acc_num]["attempts"] += 1
        print("❌ Incorrect PIN.")
        if accounts[acc_num]["attempts"] >= 3:
            accounts[acc_num]["locked"] = True
            print("🔒 Account locked after 3 failed attempts.")
        save_accounts(accounts)

# Main Menu
def main():
    init_accounts()
    accounts = load_accounts()

    while True:
        print("\n💳 ATM SYSTEM")
        print("1. Login")
        print("2. Register New Account")
        print("3. Exit")

        opt = input("Choose option (1-3): ")

        if opt == '1':
            login(accounts)
        elif opt == '2':
            register_account(accounts)
        elif opt == '3':
            print("👋 Thank you for using ATM System.")
            break
        else:
            print("⚠️ Invalid option.")

main()

