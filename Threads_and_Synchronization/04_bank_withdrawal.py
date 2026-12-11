import threading
import time

class BankAccount:

    def __init__(self,balance):
        self.balance=balance
        self.lock=threading.Lock()

    def withdraw(self,amount):
        with self.lock:
            if(amount>self.balance):
                print("Insufficient balance")
                return
            time.sleep(0.1)
            print("Withdrawing Successfully :",amount)
            self.balance-=amount

def main():
    account=BankAccount(1000)
    t1=threading.Thread(target=account.withdraw,args=(700,))
    t2=threading.Thread(target=account.withdraw,args=(500,))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    print("Balance =",account.balance)

if __name__ == "__main__":
    main()