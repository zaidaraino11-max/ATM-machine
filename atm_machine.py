import time
from datetime import datetime

accounts = {
    "03023456789": {
        "pin": "1978",
        "balance": 20000,
        "history": []
    },
    "03123456789": {
        "pin": "1234",
        "balance": 15000,
        "history": []
    },
    "03234567890": {
        "pin": "5678",
        "balance": 30000,
        "history": []
    }
}


def menu():
    print("""
=====================
      ATM MENU
=====================
1. Check Balance
2. Deposit Money
3. Withdraw Money
4. Transaction History
0. Exit
=====================
""")


num_attempt = 0
run = True

while run:

   
    while True:
        acc_num = input("Enter 11 Digit Account Number: ")

        if len(acc_num) != 11 or not acc_num.isdigit():
            print("Invalid account number.")
            num_attempt += 1

            if num_attempt >= 3:
                print("Limit exceeded!")
                exit()

            continue

        if acc_num not in accounts:
            print("Account not found.")
            num_attempt += 1

            if num_attempt >= 3:
                print("Limit exceeded!")
                exit()

            continue

        break

    current_account = accounts[acc_num]

    
    pin_attempt = 0

    while pin_attempt < 3:
        acc_pin = input("Enter Account PIN: ")

        print("Checking PIN...")
        time.sleep(2)

        if acc_pin == current_account["pin"]:
            print("Logged in successfully.")
            break

        print("Wrong PIN.")
        pin_attempt += 1

    if pin_attempt == 3:
        print("PIN limit exceeded!")
        exit()

    
    while True:

        menu()

        try:
            choice = int(input("Enter Choice: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice < 0 or choice > 4:
            print("Invalid choice.")
            continue

        
        if choice == 1:

            print(f"""
***************
ATM RECEIPT

Account Balance : Rs.{current_account["balance"]}

Date : {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}

Thank You
***************
""")

            current_account["history"].append(
                f'{datetime.now().strftime("%d-%m-%Y %H:%M:%S")} - Balance Checked'
            )

        
        elif choice == 2:

            try:
                amount = int(input("Enter Amount To Deposit: "))
            except ValueError:
                print("Invalid amount.")
                continue

            if amount <= 0:
                print("Amount must be greater than 0.")
                continue

            current_account["balance"] += amount

            print("Processing...")
            time.sleep(2)

            print(f"""
***************
ATM RECEIPT

Deposit : Rs.{amount}
Balance : Rs.{current_account["balance"]}

Date : {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}

Thank You
***************
""")

            current_account["history"].append(
                f'{datetime.now().strftime("%d-%m-%Y %H:%M:%S")} - Deposited Rs.{amount}'
            )

        
        elif choice == 3:

            try:
                amount = int(input("Enter Amount To Withdraw: "))
            except ValueError:
                print("Invalid amount.")
                continue

            if amount <= 0:
                print("Amount must be greater than 0.")
                continue

            if amount > current_account["balance"]:
                print("Insufficient balance.")
                continue

            current_account["balance"] -= amount

            print("Processing...")
            time.sleep(2)

            print(f"""
***************
ATM RECEIPT

Withdraw : Rs.{amount}
Balance  : Rs.{current_account["balance"]}

Date : {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}

Thank You
***************
""")

            current_account["history"].append(
                f'{datetime.now().strftime("%d-%m-%Y %H:%M:%S")} - Withdraw Rs.{amount}'
            )

        
        elif choice == 4:

            print("\n========== TRANSACTION HISTORY ==========")

            if len(current_account["history"]) == 0:
                print("No transactions found.")
            else:
                for transaction in current_account["history"]:
                    print(transaction)

            print("=========================================")

        
        elif choice == 0:
            print("Thank you for using our ATM!")
            run = False
            break