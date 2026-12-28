class Payment:
    def payment_method(self):
        print("Select a payment method.")

class Bkash(Payment):
    def payment_method(self):
        print("Payment completed using Bkash.")

class Card(Payment):
    def payment_method(self):
        print("Payment completed using Credit Card.")

class Cash(Payment):
    def payment_method(self):
        print("Payment completed using Cash.")

payment1=Payment()
payment1.payment_method()
bkash1=Bkash()
bkash1.payment_method()
card1=Card()
card1.payment_method()
cash1=Cash()
cash1.payment_method()