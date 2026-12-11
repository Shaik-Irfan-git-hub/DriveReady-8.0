class Payment:
    def pay(self,amount):
        print(f"Payment of ₹{amount}")

class CreditCardPayment(Payment):
    def pay(self, amount):
        print(f'Paid ₹{amount} using Credit Card ')

class UPIPayment(Payment):
    def pay(self,amount):
        print(f'Paid ₹{amount} using UPI')

class CashPayment(Payment):
    def pay(self,amount):
        print(f'Paid ₹{amount} using Cash')

class CryptoPayment:
    def pay(self,amount):
        print(f'Paid ₹{amount} using Crypto')

def main():
    payments = [
        CreditCardPayment(),
        UPIPayment(),
        CashPayment(),
        CryptoPayment()
    ]

    amounts = [5000, 2000, 1000,7000]

    for payment, amount in zip(payments, amounts):
        payment.pay(amount)


if __name__ == "__main__":
    main()