class A:
    def display1(self):
        print("I am in class A.")

class B(A):
    def display2(self):
        print("I am in class B.")

class C(A):
    def display3(self):
        print("I am in class C.")

class D(B,C):
    def display4(self):
        print("I am in class D.")

obj1=A()
obj1.display1()

obj2=B()
obj2.display2()
obj2.display1()

obj3=C()
obj3.display3()
obj3.display1()

obj4=D()
obj4.display1()
obj4.display2()
obj4.display3()
obj4.display4()