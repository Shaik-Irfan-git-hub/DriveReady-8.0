class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
        else:
            print("Amount should greate than 0")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount should be greater than 0")
        elif amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount

def main():
    a1 = BankAccount("Irfan", 10000)
    a2 = BankAccount("Ramu", 5000)

    # Initial balances
    print("Initial Balances:")
    print(a1.name, a1.balance)
    print(a2.name, a2.balance)

    # Valid deposit
    a1.deposit(5000)

    # Invalid deposit
    a2.deposit(-1000)

    # Valid withdrawal
    a1.withdraw(3000)

    # Withdrawal greater than balance
    a2.withdraw(10000)

    # Final balances
    print("\nFinal Balances:")
    print(a1.name, a1.balance)
    print(a2.name, a2.balance)

    # Test direct access to private attribute
    print(a1.__balance)


if __name__ == "__main__":
    main()

