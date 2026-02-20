from modules.account import (
    create_account,
    deposit_money,
    withdraw_money,
    view_accounts,
    view_transactions,
    search_account,
    check_balance
)
def menu():
    while True:
        print("\n====== BANK MANAGEMENT SYSTEM ======")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. View All Accounts")
        print("5. View Transactions")
        print("6. Search Account")
        print("7. Check Balance")
        print("8. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            create_account()
        elif choice == "2":
            deposit_money()
        elif choice == "3":
            withdraw_money()
        elif choice == "4":
            view_accounts()
        elif choice == "5":
            view_transactions()
        elif choice == "6":
            search_account()
        elif choice == "7":
            check_balance()
        elif choice == "8":
            print("Thank you. Exiting...")
            break
        else:
            print("Invalid choice")
menu()
