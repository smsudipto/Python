class Product:
    def __init__(self,price):
        self.price=price

    def __mul__(self, other):
        return self.price * other.price

product1 = Product(100)
product2 = Product(5)
total = product1 * product2
print("Total Price of Products:", total)