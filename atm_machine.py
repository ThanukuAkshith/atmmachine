from accounts import accounts
from atm_functions import ATMFunctions

class ATM(ATMFunctions):
    def __init__(self, accounts):
        super().__init__(accounts)

    def menu(self):
        while True:
            print("\n ====== ATM Machine ======")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Transaction History")
            print("5. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                name = input("Enter your name: ")
                pin = input("Enter your PIN: ")
                if pin.isdigit():
                    self.check_balance(name, int(pin))
                else:
                    print("PIN must be numeric.")

            elif choice == "2":
                name = input("Enter your name: ")
                pin = input("Enter your PIN: ")
                amount = input("Enter amount to deposit: ")
                if pin.isdigit() and amount.isdigit():
                    self.deposit(name, int(pin), int(amount))
                else:
                    print("PIN and amount must be numeric.")

            elif choice == "3":
                name = input("Enter your name: ")
                pin = input("Enter your PIN: ")
                amount = input("Enter amount to withdraw: ")
                if pin.isdigit() and amount.isdigit():
                    self.withdraw(name, int(pin), int(amount))
                else:
                    print("PIN and amount must be numeric.")

            elif choice == "4":
                name = input("Enter your name: ")
                pin = input("Enter your PIN: ")
                if pin.isdigit():
                    self.show_transactions(name, int(pin))
                else:
                    print("PIN must be numeric.")

            elif choice == "5":
                print("Thank you for using the ATM. Goodbye!")
                break
            else:
                print("Invalid choice. Try again.")


# Run program
if __name__ == "__main__":
    atm = ATM(accounts)
    atm.menu()
