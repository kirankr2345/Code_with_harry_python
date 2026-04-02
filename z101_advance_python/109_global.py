a = 34
def abc():
    global a
    a = 54
    print(a)



abc()
print(a)