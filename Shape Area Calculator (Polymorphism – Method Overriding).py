class Shape:
    def area(self):
        print("Calculating area of a shape.")

class Rectangle(Shape):
    def __init__(self,high,width):
        self.high=high
        self.width=width
    def area(self):
        print("Rectangle Area:",self.high * self.width)

class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        print("Circle Area:",3.1416 * self.radius * self.radius)

shape1=Shape()
shape1.area()
rectangle1=Rectangle(10, 5)
rectangle1.area()
circle1=Circle(7)
circle1.area()