class company:
    name = "kiran"
    salary  = 70000
    def details(self):
        print(f"The worker name is {self.name} and the salary is {self.salary} ")



class employee:
    company = "microsoft"  
    def details2(self):    
        print(f"the company name is {self.company}")

class main(company, employee):
    city = "davanagere"
    def details3(self):
        print(f"the city is {self.city}")

result = main()
result.details()
result.details2()
result.details3()