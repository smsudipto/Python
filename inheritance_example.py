class shape:
    def __init__(self,base,length):
        self.base=base
        self.length=length


class triangle(shape):
    def calculate_area(self):
        T=1/2*self.base*self.length
        print(f"Triangle area is:{T}")  
        
class rectangle(shape):
    def calculate_area(self):
        R=self.base*self.length
        print(f"Rectangle area is :{R}")


tr=triangle(10,20)
tr.calculate_area()
re=rectangle(10,20)
re.calculate_area()
    