# Name: Palak Kumari
# ERP ID :RU-25-10940
# Unit: 3
# Question Number: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_number, name, balance=0):
        self._account_number = account_number
        self.name = name
        self.__balance = float(balance)
        self.transaction_history = []
        BankAccount.total_accounts += 1
        self.transaction_history.append(f"Account opened with balance {balance:.2f}")

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) >= 6

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate >= 0:
            cls.interest_rate = new_rate
            print("Interest rate updated.")
        else:
            print("Interest rate cannot be negative.")

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
            return
        self.__balance += amount
        self.transaction_history.append(f"Deposited {amount:.2f}")
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance. Overdraft is not allowed.")
        else:
            self.__balance -= amount
            self.transaction_history.append(f"Withdrawn {amount:.2f}")
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if amount <= 0:
            print("Amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance for transfer.")
        else:
            self.__balance -= amount
            other.__balance += amount
            self.transaction_history.append(f"Transferred {amount:.2f} to {other._account_number}")
            other.transaction_history.append(f"Received {amount:.2f} from {self._account_number}")
            print("Transfer successful.")

    def show_details(self):
        print(f"Account: {self._account_number} | Name: {self.name} | Balance: Rs. {self.__balance:.2f}")

accounts = {}

while True:
    print("\n1.Create account  2.Deposit  3.Withdraw  4.Transfer")
    print("5.Show account  6.Update interest rate  7.Show history  0.Exit")
    choice = input("Choose: ")

    if choice == "1":
        acc = input("Enter account number (at least 6 digits): ")
        if not BankAccount.validate_account_number(acc):
            print("Invalid account number.")
        elif acc in accounts:
            print("Account already exists.")
        else:
            name = input("Enter account holder name: ")
            balance = float(input("Opening balance: "))
            if balance < 0:
                print("Opening balance cannot be negative.")
            else:
                accounts[acc] = BankAccount(acc, name, balance)
                print("Account created.")
    elif choice in ("2", "3", "5", "7"):
        acc = input("Enter account number: ")
        if acc not in accounts:
            print("Account not found.")
            continue
        account = accounts[acc]
        if choice == "2":
            account.deposit(float(input("Deposit amount: ")))
        elif choice == "3":
            account.withdraw(float(input("Withdrawal amount: ")))
        elif choice == "5":
            account.show_details()
            print("Bank interest rate:", BankAccount.interest_rate, "%")
        else:
            print("Transaction history:")
            for item in account.transaction_history:
                print("-", item)
    elif choice == "4":
        source = input("From account number: ")
        target = input("To account number: ")
        if source in accounts and target in accounts and source != target:
            accounts[source].transfer(accounts[target], float(input("Amount: ")))
        else:
            print("Check both account numbers.")
    elif choice == "6":
        BankAccount.update_interest_rate(float(input("New interest rate: ")))
    elif choice == "0":
        print("Total accounts created:", BankAccount.total_accounts)
        print("Thank you for using the banking application.")
        break
    else:
        print("Invalid choice.")
