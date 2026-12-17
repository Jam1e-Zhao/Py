class Transaction:
    def __init__(self, transaction_type, amount):
        self.type = transaction_type
        self.amount = amount
    def get_amount(self):
        return self.amount
    def set_amount(self, new_amount):
        if not isinstance(new_amount, (float,int)):
            print("Amount must be a number.")
            return
        elif new_amount < 0:
            print("Number must be a positive number.")
            return
        else:
            self.amount = new_amount
    def __str__(self):
        return f"{self.type}: {self.amount:.2f} yuan"