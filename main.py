from bank import BANK

bank = BANK()

while True:

    print("""
1 Create Account
2 Deposit
3 Withdraw
4 Check Balance
5 Account Details
6 Transaction History
7 Exit
""")

    choice = int(input("Enter choice: "))

    if choice == 1:
        bank.create_account()

    elif choice == 2:
        bank.deposit()

    elif choice == 3:
        bank.withdraw()

    elif choice == 4:
        bank.check_balance()

    elif choice == 5:
        bank.account_details()

    elif choice == 6:
        bank.transactions()

    elif choice == 7:
        break

    else:
        print("Invalid choice")