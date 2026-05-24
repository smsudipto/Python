# class student:
#     roll=""
#     gpa=""

# sudipto=student()
# print(isinstance(sudipto,student))
# sudipto.roll=22235103081
# sudipto.gpa=3.28
# print(f"roll:{sudipto.roll} gpa:{sudipto.gpa}")

# shojib=student()
# print(isinstance(shojib,student))
# shojib.roll=22235103050
# shojib.gpa=3.30
# print(f"Roll:{shojib.roll} GPA:{shojib.gpa}")

# creat methode

# class student:
#     roll=""
#     gpa=""

#     def display(self):
#         print(f"roll:{self.roll} gpa:{self.gpa}")

# sudipto=student()
# sudipto.roll=22235103081
# sudipto.gpa=3.28
# sudipto.display()

# shojib=student()
# shojib.roll=22235103050
# shojib.gpa=3.30
# shojib.display()

"""creating multiple methode"""
class student:
    roll=""
    gpa=""

    def set_value(self,roll,gpa):
        self.roll=roll
        self.gpa=gpa

    def display(self):
        print(f"roll:{self.roll} gpa:{self.gpa}")


sudipto=student()
sudipto.set_value(22235103081,3.28)
sudipto.display()

shojib=student()
shojib.set_value(22235103050,3.31)
shojib.display()