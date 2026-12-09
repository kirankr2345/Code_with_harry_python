# class employee:                 
#     language = "kiram"         ##class attribute
#     salary = 120000

#     # def __init__(self,name,address):
#     #     self.name = name
#     #     self.address = address
#     #     print("this is an deatails about the person")

#     def worker(self):
#         print(f"Name is {self.language}, he got  {self.salary} salary")

    
#     def gretting(self):
#         print("good morning")



# details = employee()
# # employee.name = "kiran"
# details.worker()



# details.gretting()
# print(details.name,details.address)             ##object attribute
   

# class person:
#     fees = "Thousand",
#     place = "tumakure"
#     def __init__(self, name ,clg):
#         self.name = name
#         self.clg = clg


#     def details(self):
#         print(f"my name is {self.name} and my clg name is {self.clg} and clg fees is {self.fees}")
        
# p1 = person('kiran', 'ait')
# p1.details()
# print(p1.name,p1.clg)



# class person:
#     def __init__(self,name):
#         self.name = name

#     def greet(self):
#         return 'hello ' + self.name
    
#     def welcome(self):
#         message = self.greet()
#         print(message + ' welcome to our website')

# per = person('kiran')
# per.welcome()




# class Car:
#     def __init__(self,brand):
#         self.brand = brand

#     def show(self):
#         print(self.brand)
        

# c1 = Car('Ford')
# c1.show()



# class Rectanle:
#     def __init__(self,width,height):
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.height * self.width
# r1 = Rectanle(5,3)
# print(r1.area())
        

##INheritance

# class person:
#     def __init__(self,fname, lname):
#         self.fname = fname
#         self.lname = lname
    
#     def printname(self):
#         print(self.lname + self.lname)


# class student(person):
#     def __init__(self, fname, lname,year):
#         super().__init__(fname, lname)
#         self.graduatonyear = year

# class hod(student):
#    def __init__(self, fname, lname, year):
#        super().__init__(fname, lname, year)

# s1 = student('kiran','kr', 21)
# print(s1.graduatonyear,s1.fname,s1.lname)


# class Animal:
#     def __init__(self,name):
#         self.name = name
    
#     def speak(self):
#         print(self.name)

# class Dog(Animal):
#     def __init__(self, name):
#         super().__init__(name)

# d1 = Dog('Rex')
# d1.speak()

# class Animal:
#     def __init__(self,name):
#         self.name = name

#     def information(self):
#         print(f"hii {self.name}")

# class Dog(Animal):

#     def sound(self):
#         print("bow bow")

# t1 = Dog('kiran')
# t1.information()


##multilevel inheritance
# class Grandfather:
#     def __init__(self, grandfathername):
#         self.grandfathername = grandfathername

# class Father(Grandfather):
#     def __init__(self, fathername, grandfathername):
#         self.fathername = fathername
#         Grandfather.__init__(self, grandfathername)

# class Son(Father):
#     def __init__(self, sonname, fathername, grandfathername):
#         self.sonname = sonname
#         Father.__init__(self, fathername, grandfathername)

#     def print_name(self):
#         print('Grandfather name :', self.grandfathername)
#         print('Father name :', self.fathername)
#         print('Son name :', self.sonname)

# s1 = Son('Prince', 'Rampal', 'Lal mani')
# print(s1.grandfathername)
# s1.print_name()

# class Gradfather:
#     def __init__(self,grandfathername):
#         self.grandfathername = grandfathername

# class father(Gradfather):
#     def __init__(self, grandfathername,fathername):
#         super().__init__(grandfathername)
#         self.fathername = fathername

# class Son(father):
#     def __init__(self, grandfathername, fathername,sonname):
#         super().__init__(grandfathername, fathername)
#         self.sonname = sonname

#     def print_all(self):
#         print(f'Grandfathere name is {self.grandfathername}')
#         print(f'father name is {self.fathername}')
#         print(f' my name is {self.sonname}')

# s = Son('nagendrappa', 'ruderesh', 'kiran')
# s.print_all()


# class parent:
#     def __init__(self,name):
#         self.name = name


# class son(parent):
#     def __init__(self,name,age):
#         super().__init__(name)
#         self.age = age

# s = son('kiran', 34)
# print(s.name)

# ## Polymorphism

# class car:
#     def __init__(self,name):
#         self.name = name 

#     def move(self):
#         print("hii car")

# class boat:
#     def __init__(self,name):
#         self.name = name

#     def move(self):
#         print("hii boat")   

# c1 = car('mustang')
# b1 =boat('snail')

# for x in (c1, b1):
#     x.move()


# class mainclass:
#     def __init__(self,name, age,gender):
#         self.name = name
#         self._age = age
#         self.__gender = gender

#     def name(self):
#         print(self.name)

# class subclass(mainclass):
#     def show_age(self):
#         print(self._age)

# m = subclass('kiran',43,'male')
# print(m._age)
# m.show_age()
# print(m.__gender)



class User:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    @property
    def age(self):

        return self.name

    @age.setter
    def age(self,value):
        if not isinstance(value, int):
            raise ValueError('value is must be in integer')
        if value < 0:
            raise ValueError('value is must be in positive ')

        self._age = value

u = User('name', 34)
print(u.age)
