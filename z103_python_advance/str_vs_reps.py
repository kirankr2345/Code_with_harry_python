class employee:
    def __init__(self,name):
        self.name = name


    def __str__(self):
        print(self.name)

    def __repr__(self):
        print(self.name)

employee('kiran')
        