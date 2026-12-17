from bankaccount import BankAccount
class Bank:
    def __init__(self):
        self.accounts = []

    def create_account(self):
        account_number = input("Please enter your account number: ：")
        if len(account_number)!=5:
            print("The account number must be 5 digits.")
            return
        for a in self.accounts:
            if a.account_number == account_number:
                print("The account number already exists.")
                return
        name = input("Please enter your name: ")
        password = input("Please enter your password: ")
        new_account = BankAccount(name, account_number, password)
        self.accounts.append(new_account)
        print("Created successfully.")

    def delete_account(self, account_number):
        target=None
        for a in self.accounts:
            if a.account_number == account_number:
                target=a
                break
        if target is None:
            print("The account number does not exist.")
            return
        self.accounts.remove(target)
        print("Deleted successfully.")

    def find_account(self):
        account_number = input("Please enter your account number:")
        password = input("Please enter your password:")
        for a in self.accounts:
            if a.account_number == account_number:
                if a.password == password:
                    print("Login successfully.")
                    return a
                else:
                    print("Incorrect password.")
                    return None
        print("The account number does not exist.")
        return None

    def show_all_accounts(self):
        if len(self.accounts) == 0:
            print("No accounts found.")
            return
        print("Accounts list:")
        for a in self.accounts:
            print(a)