# class programmer:
#     company=  "microsoft"

#     def __init__(self, name, salary, city):
#         self.name = name
#         self.salary = salary
#         self.city = city

# details = programmer("kiran", 100000,"Davanagere")
# print(details.name,details.company,details.salary,details.city)




# class calculator:
#     def __init__(self,n):
#         self.n  = n

#     def square(self):
#         print(f"The square of the number is {self.n * self.n}")

#     def cube(self):
#         print(f"The square of the number is {self.n * self.n * self.n}")


#     @staticmethod
#     def greeting():
#         print("Good morning to every one")

# result = calculator(4)
# result.square()
# result.cube()
# result.greeting()






# class change_attribuete:
#     a = 4

# result = change_attribuete()

# print(result.a)
# result.a = 5
# print(result.a)
# print(change_attribuete.a)          ## if we chanege the object attribute it  doesn't change the class attribute





# from random import randint
# class train:
#     def __init__(self, trainNO):
#         self.trainNo = trainNO


#     def booking(self, fro, to):
#         print(f"You booked the ticket from {fro} to {to} and the trainNo is {self.trainNo}")

#     def status(self, status ):
#         print(f"your current status is {status}")

#     def fare(self,fro,to):
#         print(f"Ticket fare is train number is {self.trainNo} it is from {fro} to {to} and {randint(199, 5555)}")


# details  = train(232)
# details.booking("davanagere", "shimoga")
# details.status("Belagavi")
# details.fare("davanagere", "shimoga")


import random 
class bank_details():
    balance =  100000
    account_no = random.randint(111111,999999)

    def credites(self, amount ):
        self.amount = amount
        print(f" {self.amount} amount was credited to your account {self.account_no} and your current balance is  {self.balance + self.amount}")


    def debited(self, amount):
        self.amount = amount
        print(f" {self.amount} amount was credited to yor account  {self.account_no} and your current balance is  {self.balance - self.amount}")
        



a = bank_details()
a.credites(34343)
a.debited(5543)