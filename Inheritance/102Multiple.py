class employe:
    a = 1

class programmer(employe):
    b = 2

class manager(programmer):
    c = 3

o = employe()
print(o.a)

o = programmer()
print(o.a, o.b)

o = manager()
print(o.a, o.b,o.c)