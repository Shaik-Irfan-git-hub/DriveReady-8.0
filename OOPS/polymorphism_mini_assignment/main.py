from phonepe import PhonePe
from googlepay import GooglePay
from paytm import Paytm
from cashpayment import CashPayment
from transaction import Transaction
from payment_utils import process_all

def main():
    phonepe = PhonePe()
    googlepay = GooglePay()
    paytm = Paytm()
    cash = CashPayment()

    # Test __str__()
    print(phonepe)
    print(googlepay)
    print(paytm)

    print()

    # Test method overriding + duck typing
    payments = [phonepe, googlepay, paytm, cash]

    process_all(payments, 500)

    print()

    # Test operator overloading
    t1 = Transaction(500)
    t2 = Transaction(1000)

    print("Is transaction 1 greater than transaction 2?", t1 > t2)

if __name__=="__main__":
    main()

# Polymorphism used in this assignment:
#
# 1. Method Overriding:
#    PhonePe, GooglePay and Paytm override the pay() method of Payment.
#
# 2. Duck Typing:
#    process_all() calls pay() on every object without checking its class.
#    CashPayment also works even though it does not inherit Payment.
#
# 3. Operator Overloading:
#    Transaction overloads __gt__() so two Transaction objects
#    can be compared using the > operator based on their amounts.