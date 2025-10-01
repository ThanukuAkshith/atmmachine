class ATMFunctions:
    def __init__(self, accounts):
        self.accounts = accounts

    def get_account(self, name, pin):
        for acc in self.accounts:
            if acc["name"].lower() == name.lower() and acc["pin"] == pin:
                return acc
        return None

    def deposit(self, name, pin, amount):
        acc = self.get_account(name, pin)
        if acc:
            acc["balance"] += amount
            acc["transactions"].append(f"Deposited ₹{amount}")
            print(f"₹{amount} deposited successfully to {acc['name']}")
            print(f"Updated balance: ₹{acc['balance']}")
        else:
            print("Invalid name or PIN")

    def withdraw(self, name, pin, amount):
        acc = self.get_account(name, pin)
        if acc:
            if acc["balance"] >= amount:
                acc["balance"] -= amount
                acc["transactions"].append(f"Withdrew ₹{amount}")
                print(f"₹{amount} withdrawn successfully from {acc['name']}")
                print(f"Updated balance: ₹{acc['balance']}")
            else:
                print("Insufficient balance!!!")
        else:
            print("Invalid name or PIN")

    def check_balance(self, name, pin):
        acc = self.get_account(name, pin)
        if acc:
            print(f"Current balance for {acc['name']} is ₹{acc['balance']}")
        else:
            print("Invalid name or PIN")

    def show_transactions(self, name, pin):
        acc = self.get_account(name, pin)
        if acc:
            print(f"\nTransaction History for {acc['name']}:")
            if acc["transactions"]:
                for transaction in acc["transactions"]:
                    print(" ", transaction)
            else:
                print("No transactions yet.")
        else:
            print("Invalid name or PIN")
