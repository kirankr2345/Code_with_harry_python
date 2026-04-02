class employee:                 
    language = "kiram"         ##class attribute
    salary = 120000

    # def __init__(self,name,address):
    #     self.name = name
    #     self.address = address
    #     print("this is an deatails about the person")

    def worker(self):
        print(f"Name is {self.language}, he got {self.salary} salary")


    def gretting(self):
        print("good morning")



details = employee()
# employee.name = "kiran"
details.worker()


details.gretting()
# print(details.name,details.address)             ##object attribute
   