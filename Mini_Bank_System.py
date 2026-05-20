from datetime import datetime


# ---------------------------
# Transaction Class
# ---------------------------
class Transaction:
    def __init__(self, tx_type, amount, balance_after):
        self.tx_type = tx_type
        self.amount = amount
        self.balance_after = balance_after
        self.timestamp = datetime.now()

    def __str__(self):
        return f"{self.timestamp} | {self.tx_type} | {self.amount} | Balance: {self.balance_after}"


# ---------------------------
# Account Class (Encapsulation)
# ---------------------------
class Account:
    def __init__(self, account_number, owner_name):
        self.account_number = account_number
        self.owner_name = owner_name
        self.__balance = 0  # private attribute
        self.__transactions = []

    # abstraction: user doesn't see internal logic
    def deposit(self, amount):
        if amount <= 0:
            return "Invalid deposit amount"

        self.__balance += amount
        self.__add_transaction("DEPOSIT", amount)
        return f"Deposited {amount}. New balance: {self.__balance}"

    def withdraw(self, amount):
        if amount <= 0:
            return "Invalid withdrawal amount"

        if amount > self.__balance:
            return "Insufficient funds"

        self.__balance -= amount
        self.__add_transaction("WITHDRAW", amount)
        return f"Withdrew {amount}. New balance: {self.__balance}"

    def get_balance(self):
        return self.__balance

    def get_statement(self):
        return "\n".join(str(tx) for tx in self.__transactions)

    # private helper method
    def __add_transaction(self, tx_type, amount):
        tx = Transaction(tx_type, amount, self.__balance)
        self.__transactions.append(tx)


# ---------------------------
# User Class
# ---------------------------
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.accounts = []

    def create_account(self, account_number):
        account = Account(account_number, self.name)
        self.accounts.append(account)
        return account

    def get_accounts(self):
        return self.accounts


# ---------------------------
# Bank Class (System Controller)
# ---------------------------
class Bank:
    def __init__(self, name):
        self.name = name
        self.users = []

    def register_user(self, user):
        self.users.append(user)
        return f"User {user.name} registered in {self.name}"

    def find_account(self, account_number):
        for user in self.users:
            for acc in user.accounts:
                if acc.account_number == account_number:
                    return acc
        return None


# ---------------------------
# SIMULATION (REAL WORLD FLOW)
# ---------------------------

bank = Bank("AI National Bank")

# Create users
user1 = User("Päm", "pam@email.com")
user2 = User("Alex", "alex@email.com")

bank.register_user(user1)
bank.register_user(user2)

# Create accounts
acc1 = user1.create_account("A001")
acc2 = user2.create_account("A002")

# Transactions
print(acc1.deposit(5000))
print(acc1.withdraw(1500))
print(acc1.withdraw(10000))  # should fail

print(acc2.deposit(2000))

# Check balance
print("\nBalance A001:", acc1.get_balance())

# Statement
print("\n--- Account Statement A001 ---")
print(acc1.get_statement())
input(" Would you like to rich like 30BG? ")