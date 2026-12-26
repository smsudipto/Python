class Student:
    def __init__(self,name,marks):
        self.name = name
        self.__marks = marks

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self,marks):
        if marks>=0 and marks<=100:
            self.__marks=marks
            print("Marks update successfully.")
        else:
            print("Invalid marks!")

student1=Student("John", 75)
print("Student Name:", student1.name )
print("Student Marks:", student1.marks)
student1.marks=805
print("Student Marks:", student1.marks)