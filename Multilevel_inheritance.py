class A:
    def display1(self):
        print("I am in class A.")

class B(A):
    def display2(self):
        print("I am in class B.")

class C(B):
    def display3(self):
        print("I am in clsas C.")

obj1=A()
obj1.display1()

obj2=B()
obj2.display2()
obj2.display1()

obj3=C()
obj3.display3()
obj3.display2()
obj3.display1()