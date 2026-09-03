class BankAccount:
    bank_name="State Bank of India"
    total_accounts=0
    interest_rate=4.0
    min_balance=500
    _next_account_number=1001

    def __init__(self,holder_name,account_type,initial_deposit,pin):
        self.holder_name=holder_name
        self._account_type=account_type
        if initial_deposit< BankAccount.min_balance:
            raise ValueError("Insufficient funds. Minimum balance 500 must remain")
        self._balance=initial_deposit
        self.__pin=pin
        self._account_number=BankAccount._next_account_number
        BankAccount._next_account_number+=1
        BankAccount.total_accounts+=1

        
        

    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self._balance

    def deposit(self,amount):
        if amount<=0:
            raise ValueError("Deposite amount must be positive")
        self._balance+=amount
        return f"Deposit {amount} -> {self._balance}"

    def __verify_pin(self,pin):
        return pin==self.__pin

    def withdraw(self,amount,pin):
        if amount<=0:
            raise ValueError("Withdraw amount must be postive")
        if not self.__verify_pin(pin):
            raise ValueError("Incorrect PIN")
        if (self._balance - amount) < BankAccount.min_balance:
            raise ValueError("Insufficient funds. Minimum balance 500 must remain")
        
        self._balance-=amount
        return f"Withdraw {amount} -> {self._balance}"  

    def change_pin(self,old_pin,new_pin):
        if not self.__verify_pin(old_pin):
            raise ValueError("Incorrect PIN")
        if not isinstance(new_pin, int):
            raise TypeError("PIN must be an integer")
        if len(str(new_pin))!=4:
            raise ValueError("PIN must be 4 digits")
        self.__pin=new_pin
        return "PIN changed successfully"

    def add_annual_interest(self):
        interest=self._balance*BankAccount.interest_rate/100
        self._balance+=interest
        return f"Intrest added: {interest}"

    @classmethod
    def get_total_accounts(cls):
        return f"Total accounts:  {cls.total_accounts}"

    @staticmethod
    def is_valid_amount(amount):
        if amount>0:
            return True
        else:
            return False

    def __str__(self):
        return f"Account[{self._account_number}] {self.holder_name} | {self._account_type} | Rs.{self._balance:,.2f}"



def main():
    print(f"Bank: {BankAccount.bank_name}")
    a1=BankAccount("Ravi Knumar","Savings",5000,1234)
    a2=BankAccount("Anita Sharma","Current",20000,4321)
    print(a1)
    print(a2)
    print(BankAccount.get_total_accounts())
    print(a1.deposit(2000))
    print(a1.withdraw(1500,1234))
    print(a1.add_annual_interest())
    print(f"Balance now: {a1.balance}")

    print(a1.change_pin(1234,5678))

    try:
        print(a1.withdraw(1000,1111))
    except ValueError as e:
        print("Blocked (wrong PIN)",e)

    try:
        print(a1.withdraw(5000,5678))
    except ValueError as e:
        print("Blocked (below min): ",e)

    try:
        print(a1.deposit(-20))
    except ValueError as e:
        print("Blocked (negative): ",e)

    try:
        a1.balance=2000
    except AttributeError as e:
        print("Blocked (write balance): ",e)


if __name__=="__main__":
    main()

# balance is read-only so it cannot be changed directly.
# It must be modified only through deposit(), withdraw(), and
# add_annual_interest(), which perform all required validations.
# holder_name can safely remain public because changing a customer's
# name does not affect the account balance or violate banking rules.






