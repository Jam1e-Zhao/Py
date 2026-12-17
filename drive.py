from bank import Bank
def input_amount():
    while True:
        try:
            amount = float(input("Please enter your amount: "))
            return amount
        except ValueError:
            print("Invalid amount.Write again.")
            continue


def menu():
    print("========== BANK SYSTEM ==========")
    print("1. create account")
    print("2. delete account")
    print("3. login account")
    print("4. Display all accounts")
    print("5. Exit the system")
    print("==================================")


def main():
    bank = Bank()
    while True:
        menu()
        try:
            choice = int(input("Please enter your choice: ："))
        except ValueError:
            print("Please enter a number.Write again.！")
            continue

        if choice == 1:
            bank.create_account()
        elif choice == 2:
            account = bank.find_account()
            if account is None:
                print("The account does not exist.")
            else:
               bank.delete_account(account.account_number)
        elif choice == 3:
            account = bank.find_account()
            if account is None:
                continue
            while True:
                print("\n------ Account operations ------")
                print("1. check balance")
                print("2. deposit")
                print("3. withdraw")
                print("4. view transactions records")
                print("5. exit")
                try:
                    operation = int(input("Please enter your choice: "))
                except ValueError:
                    print("Please enter a number. Write again.")
                    continue

                if operation == 1:
                    print(f"Current balance：{account.balance:.2f} yuan")
                elif operation == 2:
                    amount = input_amount()
                    account.deposit(amount)
                elif operation == 3:
                    amount = input_amount()
                    account.withdraw(amount)
                elif operation == 4:
                    account.show_transactions()
                elif operation == 5:
                    print("Exit.")
                    break
                else:
                    print("Do not have this choice.")
        elif choice == 4:
            bank.show_all_accounts()
        elif choice == 5:
            print("Thank you for your time.")
            break
        else:
            print("DO not have this choice.")


if __name__ == "__main__":
    main()