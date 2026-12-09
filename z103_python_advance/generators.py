# def func():

#     yield 5
#     yield 4
#     yield 3
#     yield 2
#     yield 5

# values = func()
# print(values.__next__())
# print(values.__next__())
# print(values.__next__())


def num():
    n = 1

    while n <= 10:
        sq = n*n
        yield sq
        n += 1

values = num()
print(values.__next__())


for i in values:
    print(i)


