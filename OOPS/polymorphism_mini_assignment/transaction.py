
class Transaction:

    def __init__(self,amount):
        self.amount=amount

    def __gt__(self, other):
        return self.amount>other.amount