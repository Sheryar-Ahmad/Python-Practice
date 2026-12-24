class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount
        self.history.append("Deposited: " + str(amount))
        print("Deposited", amount, "| New Balance:", self.balance)

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdraw amount must be positive.")
            return
        if amount > self.balance:
            print("Insufficient funds! Current balance:", self.balance)
            return
        self.balance -= amount
        self.history.append("Withdrew: " + str(amount))
        print("Withdrew", amount, "| New Balance:", self.balance)

    def show_history(self):
        print("\n--- TRANSACTION HISTORY ---")
        if not self.history:
            print("No transactions yet.")
        else:
            for item in self.history:
                print(" -", item)
        print("---------------------------\n")


if __name__ == "__main__":
    acc = BankAccount("Ali", 500)

    acc.deposit(200)
    acc.withdraw(150)
    acc.withdraw(1000)
    acc.deposit(-50)

    acc.show_history()
    print("Final Balance for", acc.owner, ":", acc.balance)
