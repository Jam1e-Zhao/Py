from transaction import Transaction
class BankAccount:
    def __init__(self, name, account_number, password):
        self.name = name
        self.account_number = account_number
        self.password = password
        self.balance = 0.0
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            print("The deposit amount is not valid.")
            return
        self.balance += amount
        record = Transaction("deposit", amount)
        self.transactions.append(record)
        print(f"Deposit successfully.Current balance：{self.balance:.2f} yuan")

    def withdraw(self, amount):
        if amount <= 0:
            print("The withdrawal amount is not valid.")
            return
        elif amount > self.balance:
            print("Insufficient balance.")
            return
        else:
            self.balance -= amount
            record = Transaction("withdraw", amount)
            self.transactions.append(record)
            print(f"Withdraw successfully.Current balance：{self.balance:.2f} yuan")

    def show_transactions(self):
        print(f"\n{self.name} 's transaction records：")
        if len(self.transactions) == 0:
            print("No transaction records.")
            return
        for i, record in enumerate(self.transactions, start=1):
            print(f"{i}. {record}")

    def __str__(self):
        return  f"Name：{self.name}\nAccount_number：{self.account_number}\nBalance：{self.balance:.2f} yuan"