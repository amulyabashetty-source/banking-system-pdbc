import random
from db import get_connection


class BANK:

    def account_exists(self, acc):

        con = get_connection()
        cursor = con.cursor()

        cursor.execute(
            "SELECT Account_Number FROM holder_details WHERE Account_Number=%s",
            (acc,)
        )

        data = cursor.fetchone()

        con.close()

        return data


    def create_account(self):

        con = get_connection()
        cursor = con.cursor()

        print("===== Create Account =====")

        name = input("Enter Holder Name: ")

        # age validation
        while True:
            try:
                age = int(input("Enter Age: "))
                if age >= 18:
                    break
                else:
                    print("Age must be 18 or above")
            except ValueError:
                print("Invalid age. Enter a number.")

        aadhar = input("Enter Aadhar: ")
        mobile = input("Enter Mobile: ")

        # account type validation
        while True:
            account_type = input("Enter account type (saving/zero): ").lower()

            if account_type in ["saving", "zero"]:
                break
            else:
                print("Invalid account type. Enter saving or zero.")

        balance = 1000 if account_type == "saving" else 500

        account_no = random.randint(10**9, 10**10 - 1)

        sql = """
        INSERT INTO holder_details
        (Account_Number,Account_Type,Holder_Name,Age,Mobile,Aadhar,IFSC,Balance)
        VALUES(%s,%s,%s,%s,%s,%s,%s,%s)
        """

        data = (
            account_no,
            account_type,
            name,
            age,
            mobile,
            aadhar,
            "IFSC0123",
            balance
        )

        cursor.execute(sql, data)

        trans_sql = """
        INSERT INTO transactions(Account_Number,Type,Amount)
        VALUES(%s,%s,%s)
        """

        cursor.execute(trans_sql, (account_no, "Deposit", balance))

        con.commit()

        print("Account created successfully")
        print("Account Number:", account_no)

        con.close()


    def deposit(self):

        con = get_connection()
        cursor = con.cursor()

        acc = int(input("Enter Account Number: "))

        if not self.account_exists(acc):
            print("Account not found")
            return

        # deposit validation
        while True:
            try:
                amount = float(input("Enter deposit amount: "))
                if amount > 0:
                    break
                else:
                    print("Amount must be greater than 0")
            except ValueError:
                print("Invalid input. Enter a number.")

        sql = "UPDATE holder_details SET Balance = Balance + %s WHERE Account_Number=%s"

        cursor.execute(sql, (amount, acc))

        trans_sql = """
        INSERT INTO transactions(Account_Number,Type,Amount)
        VALUES(%s,%s,%s)
        """

        cursor.execute(trans_sql, (acc, "Deposit", amount))

        con.commit()

        print("Deposit successful")

        con.close()


    def withdraw(self):

        con = get_connection()
        cursor = con.cursor()

        acc = int(input("Enter Account Number: "))

        if not self.account_exists(acc):
            print("Account not found")
            return

        # withdraw validation
        while True:
            try:
                amount = float(input("Enter withdraw amount: "))
                if amount > 0:
                    break
                else:
                    print("Amount must be greater than 0")
            except ValueError:
                print("Invalid input. Enter a number.")

        sql = "SELECT Balance FROM holder_details WHERE Account_Number=%s"

        cursor.execute(sql, (acc,))

        data = cursor.fetchone()

        balance = data[0]

        if amount > balance:
            print("Insufficient balance")
            return

        update_sql = "UPDATE holder_details SET Balance = Balance - %s WHERE Account_Number=%s"

        cursor.execute(update_sql, (amount, acc))

        trans_sql = """
        INSERT INTO transactions(Account_Number,Type,Amount)
        VALUES(%s,%s,%s)
        """

        cursor.execute(trans_sql, (acc, "Withdraw", amount))

        con.commit()

        print("Withdraw successful")

        con.close()


    def check_balance(self):

        con = get_connection()
        cursor = con.cursor()

        acc = int(input("Enter Account Number: "))

        cursor.execute(
            "SELECT Balance FROM holder_details WHERE Account_Number=%s",
            (acc,)
        )

        data = cursor.fetchone()

        if data:
            print(f"Balance: ₹{data[0]:.2f}")
        else:
            print("Account not found")

        con.close()


    def account_details(self):

        con = get_connection()
        cursor = con.cursor()

        acc = int(input("Enter Account Number: "))

        cursor.execute(
            "SELECT * FROM holder_details WHERE Account_Number=%s",
            (acc,)
        )

        data = cursor.fetchone()

        if data is None:
            print("Account not found")

        else:
            print("Account Number :", data[0])
            print("Account Type   :", data[1])
            print("Holder Name    :", data[2])
            print("Age            :", data[3])
            print("Mobile         :", data[4])
            print("Aadhar         :", data[5])
            print("IFSC           :", data[6])
            print(f"Balance        : ₹{data[7]:.2f}")
            print("Created Date   :", data[8])

        con.close()


    def transactions(self):

        con = get_connection()
        cursor = con.cursor()

        acc = int(input("Enter Account Number: "))

        cursor.execute(
            "SELECT * FROM transactions WHERE Account_Number=%s",
            (acc,)
        )

        rows = cursor.fetchall()

        if not rows:
            print("No transactions found")

        else:
            for r in rows:
                print("Transaction ID :", r[0])
                print("Account Number :", r[1])
                print("Type           :", r[2])
                print(f"Amount         : ₹{r[3]:.2f}")
                print("Time           :", r[4])
                print("-----------------------------")

        con.close()