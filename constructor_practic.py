class student:
    roll=""
    name=""

    def __init__(self,roll,name):
        self.roll=roll
        self.name=name
    
    def display(self):
        print(f"roll:{self.roll}  name:{self.name}")
    
sudipto=student(22235103081,"sudipto")
sudipto.display()

shojib=student(22235103050,"shojib")
shojib.display()


        