#parent class,super class ,base class
#child class ,sub class ,drive class
class phone:
    def call(self):
        print("Send call.")
    def messege(self):
        print("Send messege.")

class svmsung(phone):
    def photo(self):
        print("Show photo.")


t2=svmsung()
t2.photo()
t2.call()
t2.messege()