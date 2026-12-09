# num = [2,43,454,566,665,6,534,3,4]

# iter = iter(num)

# print(iter.__next__())
# print(iter.__next__())


class topten():
    def __init__(self):
        self.num = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.num <= 10:
            val = self.num
            self.num += 1

            return val
        else:
            raise StopIteration
values = topten()
print(values.__next__())

for i in values:
    print(i)
