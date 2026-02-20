import mysql.connector
from db import get_connection
def create_account():
    name = input("Enter account holder name: ").strip()

    mobile = input("Enter mobile number: ").strip()
    if not mobile.isdigit() or len(mobile) != 10:
        print(" Invalid mobile number.")
        return

    email = input("Enter email address: ").strip()
    if "@" not in email or "." not in email:
        print(" Invalid email address.")
        return

    address = input("Enter address: ").strip()
    if len(address) < 5:
        print(" Address too short.")
        return

    try:
        balance = int(input("Enter initial balance: "))
        if balance < 0:
            print(" Balance cannot be negative.")
            return
    except ValueError:
        print(" Balance must be numeric.")
        return

    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO accounts (name, mobile, email, address, balance)
        VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(query, (name, mobile, email, address, balance))
        conn.commit()

        account_number = cursor.lastrowid

        print("\n Account created successfully!")
        print(f" Your account number is: {account_number}")

    except mysql.connector.IntegrityError:
        print(" Mobile number or Email already exists.")

    finally:
        cursor.close()
        conn.close()

def deposit_money():
    acc_no = int(input("Enter account number: "))
    amount = int(input("Enter deposit amount: "))

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE accounts SET balance = balance + %s WHERE account_no = %s",
        (amount, acc_no)
    )

    if cursor.rowcount == 0:
        print(" Account not found")
    else:
        cursor.execute(
            "INSERT INTO transactions (account_no, txn_type, amount) VALUES (%s, %s, %s)",
            (acc_no, "DEPOSIT", amount)
        )
        conn.commit()
        print(" Amount deposited successfully!")

    cursor.close()
    conn.close()
def withdraw_money():
    acc_no = int(input("Enter account number: "))
    amount = int(input("Enter withdraw amount: "))

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT balance FROM accounts WHERE account_no = %s",
        (acc_no,)
    )
    result = cursor.fetchone()

    if result is None:
        print("Account not found")
    elif result[0] < amount:
        print(" Insufficient balance")
    else:
        cursor.execute(
            "UPDATE accounts SET balance = balance - %s WHERE account_no = %s",
            (amount, acc_no)
        )
        cursor.execute(
            "INSERT INTO transactions (account_no, txn_type, amount) VALUES (%s, %s, %s)",
            (acc_no, "WITHDRAW", amount)
        )
        conn.commit()
        print(" Amount withdrawn successfully!")

    cursor.close()
    conn.close()
def view_accounts():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT account_no, name, mobile, email, address, balance FROM accounts"
    )
    rows = cursor.fetchall()

    if not rows:
        print(" No accounts found")
    else:
        print("\n--- ACCOUNT DETAILS ---")
        print("AccNo | Name | Mobile | Email | Address | Balance")
        print("-" * 80)
        for acc, name, mob, email, addr, bal in rows:
            print(f"{acc} | {name} | {mob} | {email} | {addr} | {bal}")

    cursor.close()
    conn.close()


def view_transactions():
    acc_no = int(input("Enter account number: "))

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT txn_type, amount, txn_time FROM transactions WHERE account_no = %s",
        (acc_no,)
    )
    rows = cursor.fetchall()

    if not rows:
        print(" No transactions found for this account")
    else:
        print(f"\n--- TRANSACTION HISTORY FOR ACCOUNT {acc_no} ---")
        print("Type\t\tAmount\tTime")
        print("-" * 50)
        for ttype, amt, time in rows:
            print(f"{ttype}\t\t{amt}\t{time}")

    cursor.close()
    conn.close()
def search_account():
    print("\nSearch by:")
    print("1. Account Number")
    print("2. Mobile Number")

    choice = input("Enter choice: ")

    conn = get_connection()
    cursor = conn.cursor()

    if choice == "1":
        acc_no = int(input("Enter account number: "))
        cursor.execute(
            "SELECT account_no, name, mobile, email, address, balance FROM accounts WHERE account_no = %s",
            (acc_no,)
        )
    elif choice == "2":
        mobile = input("Enter mobile number: ")
        cursor.execute(
            "SELECT account_no, name, mobile, email, address, balance FROM accounts WHERE mobile = %s",
            (mobile,)
        )
    else:
        print(" Invalid option")
        cursor.close()
        conn.close()
        return

    result = cursor.fetchone()

    if result:
        acc, name, mob, email, addr, bal = result
        print("\n--- ACCOUNT FOUND ---")
        print(f"Account No : {acc}")
        print(f"Name       : {name}")
        print(f"Mobile     : {mob}")
        print(f"Email      : {email}")
        print(f"Address    : {addr}")
        print(f"Balance    : {bal}")
    else:
        print(" Account not found")

    cursor.close()
    conn.close()
def check_balance():
    acc_no = int(input("Enter account number: "))

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT balance FROM accounts WHERE account_no = %s",
        (acc_no,)
    )
    result = cursor.fetchone()

    if result:
        print(f" Current Balance: {result[0]}")
    else:
        print(" Account not found")

    cursor.close()
    conn.close()



