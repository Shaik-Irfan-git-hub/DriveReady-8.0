import threading
import time

class BankAccount:

    def __init__(self,balance):
        self.balance=balance
        self.lock=threading.RLock()

    def check_balance(self):
        with self.lock:
            return self.balance

    def withdraw(self,amount):
        with self.lock:
            balance=self.check_balance()
            if amount>balance:
                print("Insufficient Balance")
                return
            print("Withdrawing Successfully :",amount)
            self.balance-=amount
            print("Balance:",self.balance)



def main():
    account=BankAccount(1000)
    t1=threading.Thread(target=account.withdraw,args=(700,))
    t2=threading.Thread(target=account.withdraw,args=(500,))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    print("Total Balance:",account.balance)

if __name__=="__main__":
    main()

