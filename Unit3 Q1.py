class BankAccount:

    total_accounts = 0
    interest_rate = 5

    def _init_(self, number, balance):
        self.number = number
        self.__balance = balance
        self.history = []
        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited: " + str(amount))
            print("Deposit successful")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Withdrawal successful")
        else:
            print("Insufficient balance")

    def transfer(self, other, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transferred: " + str(amount))
            other.history.append("Received: " + str(amount))
            print("Transfer successful")
        else:
            print("Transfer failed")

    def show_balance(self):
        print("Balance:", self.__balance)

    @classmethod
    def update_interest(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate(number):
        return len(number) >= 5


accounts = {}

while True:
    print("\n1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. Show History")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        num = input("Account Number: ")
        balance = float(input("Initial Balance: "))

        if BankAccount.validate(num):
            accounts[num] = BankAccount(num, balance)
            print("Account Created")
        else:
            print("Invalid account number")

    elif choice in ["2", "3", "5", "6"]:
        num = input("Account Number: ")

        if num not in accounts:
            print("Account not found")
            continue

        acc = accounts[num]

        if choice == "2":
            acc.deposit(float(input("Amount: ")))

        elif choice == "3":
            acc.withdraw(float(input("Amount: ")))

        elif choice == "5":
            acc.show_balance()

        elif choice == "6":
            print(acc.history)

    elif choice == "4":
        a = input("Sender Account: ")
        b = input("Receiver Account: ")

        if a in accounts and b in accounts:
            amount = float(input("Amount: "))
            accounts[a].transfer(accounts[b], amount)
        else:
            print("Account not found")

    elif choice == "7":
        break

    else:
        print("Invalid choice")

print("Total Accounts:", BankAccount.total_accounts)