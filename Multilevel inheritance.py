class Person:
    def __init__(self,name ,age):
        self.name=name
        self.age=age

    def display_person(self):
        print("Name:",self.name)
        print("Age:",self.age)

class Employee(Person):
    def __init__(self,name ,age,salary):
        super().__init__(name,age)
        self.salary=salary
    def display_employee(self):
        super().display_person()
        print("Salary:",self.salary)

class Manager(Employee):
    def __init__(self,name,age,salary,department):
        super().__init__(name,age,salary)
        self.department=department
    def display_manager(self):
        super().display_employee()
        print("Department:",self.department)

manager1=Manager("John",35,50000,"Sales")
manager1.display_manager()