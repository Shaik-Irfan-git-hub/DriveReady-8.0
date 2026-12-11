from payment import Payment

class Paytm(Payment):
    def pay(self,amount):
        super().pay(amount)
        print(f"Paid ₹{amount} using Paytm")

    def __str__(self):
        return "Paytm Payment"
