class employe:
    def name1(self):
        print("this is first line")
    a = 1

class programmer(employe):
    def name2(self):
        print("this is second line")
    b = 2

class manager(programmer):
    def name3(self):
        super().__init__()
        print("this is third line")
    c = 3

# o = employe()
# print(o.a)

# o = programmer()
# print(o.a, o.b)

o = manager()
o.name3()

print(o.a,o.b,o.c)