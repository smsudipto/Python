class Student:
    def __init__(self,name,marks):
        self.name = name
        self.__marks = marks

    def add_marks(self,amount):
        self.__marks +=amount
        print("Marks added successfully.")

    def deduct_marks(self,amount):
        if self.__marks >=amount:
            self.__marks -=amount
            print("Marks deducted successfully.")
        else:
            print("Insufficient marks.")

    def display(self):
        print("Student Name:",self.name)
        print("Current Marks:",self.__marks)
        print("-----------------------------")

student1=Student("John", 75)
student1.display()
student1.add_marks(10)
student1.deduct_marks(5)
student1.display()