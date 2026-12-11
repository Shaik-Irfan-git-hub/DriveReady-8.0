from payment import Payment

class GooglePay(Payment):
    def pay(self,amount):
        super().pay(amount)
        print(f"Paid ₹{amount} using GooglePay")

    def __str__(self):
        return "GooglePay Payment"
