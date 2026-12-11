class BankAccount:
    def __init__(self,account_holder,balance):
        self.account_holder=account_holder
        self.balance=balance

    def deposit(self,amount):
        self.balance+=amount

    def withdraw(self,amount):
        if amount>self.balance:
            print("Insufficient balance")
            return
        self.balance-=amount

    def display_balance(self):
        print(f'Account_Holder: {self.account_holder}')
        print(f'Balance: {self.balance}')

def main():
    c1=BankAccount('Irfan',12000)
    c2=BankAccount('Ramu',10000)

    c1.deposit(8000)
    c1.withdraw(10000)
    c1.display_balance()

    c2.deposit(10000)
    c2.withdraw(50000)
    c2.display_balance()

if __name__=="__main__":
    main()

