def process_all(payments, amount):
    for payment in payments:
        payment.pay(amount)
        print()