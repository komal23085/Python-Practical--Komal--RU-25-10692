# Name: Komal Singh
# ERP ID: RU-25-10692
# Unit: 3
# Question: 3.1 - Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, owner, balance=0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain at least 6 digits.")
        self._account_number = account_number  # protected attribute
        self.owner = owner
        self.__balance = float(balance)         # private balance
        self.transaction_history = []
        BankAccount.total_accounts += 1
        self.transaction_history.append(f"Opening balance: {self.__balance:.2f}")

    @staticmethod
    def validate_account_number(account_number):
        return str(account_number).isdigit() and len(str(account_number)) >= 6

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount
        self.transaction_history.append(f"Deposited: {amount:.2f}")
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance. Overdraft is not allowed.")
        else:
            self.__balance -= amount
            self.transaction_history.append(f"Withdrawn: {amount:.2f}")
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if amount <= 0:
            print("Transfer amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance for transfer.")
        else:
            self.__balance -= amount
            other.__balance += amount
            self.transaction_history.append(f"Transferred {amount:.2f} to {other._account_number}")
            other.transaction_history.append(f"Received {amount:.2f} from {self._account_number}")
            print("Transfer successful.")

    def show_balance(self):
        print(f"{self.owner} | Account: {self._account_number} | Balance: {self.__balance:.2f}")

    def show_history(self):
        print("\nTransaction history for", self.owner)
        for transaction in self.transaction_history:
            print("-", transaction)

accounts = {}

while True:
    print("\n--- BANK MENU ---")
    print("1.Create account  2.Deposit  3.Withdraw  4.Transfer")
    print("5.Check balance  6.Transaction history  7.Update interest rate")
    print("8.Show total accounts  0.Exit")
    choice = input("Enter choice: ")

    if choice == "0":
        break
    elif choice == "1":
        number = input("Enter account number (at least 6 digits): ")
        if number in accounts:
            print("Account already exists.")
            continue
        name = input("Enter account holder name: ")
        balance = float(input("Enter opening balance: "))
        try:
            accounts[number] = BankAccount(number, name, balance)
            print("Account created.")
        except ValueError as error:
            print(error)
    elif choice in ("2", "3", "5", "6"):
        number = input("Enter account number: ")
        account = accounts.get(number)
        if account is None:
            print("Account not found.")
            continue
        if choice == "2":
            account.deposit(float(input("Enter deposit amount: ")))
        elif choice == "3":
            account.withdraw(float(input("Enter withdrawal amount: ")))
        elif choice == "5":
            account.show_balance()
        else:
            account.show_history()
    elif choice == "4":
        source = accounts.get(input("From account number: "))
        destination = accounts.get(input("To account number: "))
        amount = float(input("Enter transfer amount: "))
        if source is None or destination is None:
            print("One or both accounts were not found.")
        else:
            source.transfer(destination, amount)
    elif choice == "7":
        try:
            rate = float(input("Enter new annual interest rate (e.g. 0.05): "))
            BankAccount.update_interest_rate(rate)
            print("Interest rate updated to", BankAccount.interest_rate)
        except ValueError as error:
            print(error)
    elif choice == "8":
        print("Total accounts:", BankAccount.total_accounts)
    else:
        print("Invalid choice.")
