class BankAccount:

    def __init__(self, username, balance, transactions):
        self.username = username
        self.balance = balance
        self.transactions = transactions

    def get_balance(self):
        print(f"{self.username}'s Balance is Rs: {self.balance}")

    def deposit(self, amount):

        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposited Rs: {amount}")
            print("Amount Deposited Successfully")

        else:
            print("Invalid Amount!")

    def withdraw(self, amount):

        if amount <= 0:
            print("Invalid Amount!")

        elif amount > self.balance:
            print("Insufficient Balance")

        else:
            self.balance -= amount
            self.transactions.append(f"Withdrawn Rs: {amount}")
            print("Please Collect Your Cash")

    def show_transactions(self):

        print(f"\n{self.username}'s Transaction History:")

        for transaction in self.transactions:
            print(transaction)


if __name__ == "__main__":

    u1 = BankAccount("Rahul", 5000, [])
    u2 = BankAccount("Raju", 10000, [])

    

    u1.get_balance()
    u1.deposit(2000)
    u1.withdraw(1000)
    u1.get_balance()
    u1.show_transactions()

    print("\n-------------------")
    
    u2.get_balance()
    u2.deposit(3000)
    u2.withdraw(2000)
    u2.get_balance()
    u2.show_transactions()
