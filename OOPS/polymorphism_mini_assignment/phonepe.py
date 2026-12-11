from payment import Payment

class PhonePe(Payment):
    def pay(self,amount):
        super().pay(amount)
        print(f"Paid ₹{amount} using PhonePe")

    def __str__(self):
        return "PhonePe Payment"

    