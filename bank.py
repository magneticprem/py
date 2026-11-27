
from datetime import datetime

accounts = {}


def create_account():

    name = input("Enter account holder name: ").strip()

    if name == "":
        print("Error: Name cannot be empty!")
        return

    account_number = str(1001 + len(accounts))

    accounts[account_number] = {
        "name": name,
        "balance": 0.0,
        "transactions": []
    }

    print("\nAccount created successfully!")
    print("Your Account Number:", account_number)


def check_account():

    account_number = input("Enter account number: ").strip()

    if account_number in accounts:

        account = accounts[account_number]

        print("\n----- ACCOUNT DETAILS -----")
        print("Account Number:", account_number)
        print("Account Holder:", account["name"])
        print("Current Balance: Rs.", account["balance"])

    else:
        print("Error: Account not found!")


def deposit_money():

    account_number = input("Enter account number: ").strip()

    if account_number not in accounts:
        print("Error: Account not found!")
        return

    try:
        amount = float(input("Enter deposit amount: "))

        if amount <= 0:
            print("Error: Amount must be greater than zero!")
            return

        account = accounts[account_number]

        account["balance"] += amount

        account["transactions"].append({
            "type": "Deposit",
            "amount": amount,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

        print("Deposit successful!")
        print("Updated Balance: Rs.", account["balance"])

    except ValueError:
        print("Error: Please enter a valid number!")


def withdraw_money():

    account_number = input("Enter account number: ").strip()

    if account_number not in accounts:
        print("Error: Account not found!")
        return

    try:
        amount = float(input("Enter withdrawal amount: "))

        if amount <= 0:
            print("Error: Amount must be greater than zero!")
            return

        account = accounts[account_number]

        if amount > account["balance"]:
            print("Error: Insufficient balance!")
            return

        account["balance"] -= amount

        account["transactions"].append({
            "type": "Withdrawal",
            "amount": amount,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

        print("Withdrawal successful!")
        print("Remaining Balance: Rs.", account["balance"])

    except ValueError:
        print("Error: Please enter a valid number!")


def transaction_history():

    account_number = input("Enter account number: ").strip()

    if account_number not in accounts:
        print("Error: Account not found!")
        return

    transactions = accounts[account_number]["transactions"]

    print("\n----- TRANSACTION HISTORY -----")

    if not transactions:
        print("No transactions available.")
        return

    for transaction in transactions:

        print("Type:", transaction["type"])
        print("Amount: Rs.", transaction["amount"])
        print("Time:", transaction["time"])
        print("--------------------------")


def main():

    while True:

        print("\n================================")
        print("       BANKSIM APPLICATION")
        print("================================")
        print("1. Create Account")
        print("2. Check Account Details")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Transaction History")
        print("6. Exit")
        print("================================")

        try:
            choice = int(input("Enter your choice (1-6): "))

            if choice == 1:
                create_account()

            elif choice == 2:
                check_account()

            elif choice == 3:
                deposit_money()

            elif choice == 4:
                withdraw_money()

            elif choice == 5:
                transaction_history()

            elif choice == 6:
                print("Thank you for using BankSim!")
                break

            else:
                print("Invalid choice! Please select 1 to 6.")

        except ValueError:
            print("Error: Please enter a valid menu number!")


if __name__ == "__main__":
    main()
