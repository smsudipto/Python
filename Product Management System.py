class Product:
    def __init__(self,product_name,price,stock):
        self.product_name=product_name
        self.__price=price
        self.__stock=stock

    def get_price(self):
        return self.__price
    
    def set_price(self,price):
        if price>0:
            self.__price=price
            print("Price updated successfully.")
        else:
            print("Price must be greater than 0.")

    def purchase(self,quantity):
        if quantity>=0 and quantity<=self.__stock:
            self.__stock-=quantity
            print("Purchase Successful.")
        else:
            print("Insufficient Stock.")

    def get_stock(self):
        return self.__stock

product1=Product("Laptop", 1000, 10)
print("Product Name:", product1.product_name)
print("Initial Price:", product1.get_price())
product1.set_price(1200)
print( product1.get_price())
product1.purchase(5)
print("Remaining Stock:",product1.get_stock())

product1.purchase(3)
print("Remaining Stock:",product1.get_stock())