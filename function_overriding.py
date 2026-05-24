class phone:
    def __init__(self):
        print("My name is sudipto Mandal.")

    


class svmsung(phone):
    #phone class is already present
    def __init__(self):
        super().__init__()
        print("My name is Hori Mandal.")


h=svmsung()
