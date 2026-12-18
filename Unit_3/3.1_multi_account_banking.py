# Name: Abhishek Kumar
# ERP/Roll Number: RU-25-10051
# Unit: 3
# Question: 3.1 - Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_number, name, balance=0):
        self._account_number = account_number  # Protected attribute
        self.name = name
        self.__balance = balance  # Private attribute
        self.transaction_history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate >= 0:
            cls.interest_rate = new_rate

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.transaction_history.append("Deposit: " + str(amount))
            return True
        return False

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:  # Overdraft protection
            self.__balance -= amount
            self.transaction_history.append("Withdraw: " + str(amount))
            return True
        return False

    def transfer(self, receiver, amount):
        if self.withdraw(amount):
            receiver.deposit(amount)
            self.transaction_history.append("Transfer to " + receiver._account_number)
            receiver.transaction_history.append("Transfer received from " + self._account_number)
            return True
        return False

    def display(self):
        print("Name:", self.name)
        print("Account number:", self._account_number)
        print("Balance:", self.__balance)
        print("Transactions:", self.transaction_history)


accounts = {}

while True:
    print("\n1.Create account 2.Deposit 3.Withdraw 4.Transfer 5.Display")
    print("6.Update interest rate 7.Total accounts 0.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        account_number = input("Enter 10-digit account number: ")
        if not BankAccount.validate_account_number(account_number):
            print("Invalid account number.")
            continue
        if account_number in accounts:
            print("Account already exists.")
            continue
        name = input("Enter account holder name: ")
        opening_balance = float(input("Enter opening balance: "))
        if opening_balance < 0:
            print("Opening balance cannot be negative.")
            continue
        accounts[account_number] = BankAccount(account_number, name, opening_balance)
        print("Account created.")

    elif choice in ("2", "3", "4", "5"):
        account_number = input("Enter your account number: ")
        if account_number not in accounts:
            print("Account not found.")
            continue
        account = accounts[account_number]

        if choice == "2":
            print("Deposit successful." if account.deposit(float(input("Amount: "))) else "Invalid amount.")
        elif choice == "3":
            print("Withdrawal successful." if account.withdraw(float(input("Amount: "))) else "Insufficient balance or invalid amount.")
        elif choice == "4":
            receiver_number = input("Enter receiver account number: ")
            if receiver_number not in accounts:
                print("Receiver account not found.")
            else:
                amount = float(input("Amount to transfer: "))
                print("Transfer successful." if account.transfer(accounts[receiver_number], amount) else "Transfer failed.")
        else:
            account.display()

    elif choice == "6":
        BankAccount.update_interest_rate(float(input("Enter new interest rate: ")))
        print("Current interest rate:", BankAccount.interest_rate)

    elif choice == "7":
        print("Total accounts:", BankAccount.total_accounts)

    elif choice == "0":
        break
    else:
        print("Invalid choice.")
