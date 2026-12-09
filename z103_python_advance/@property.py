class employee:

    def __init__(self, name, salary):
        self.name = name
        self._salary = salary

    @property
    def salary(self):
        print('Fetching an salary')
        return self._salary

    @salary.setter
    def salary(self, value):
        print(f'you want an salary of {value}')
        if value < 0:
            raise ValueError('Salary cannot be an ZERO')

        self._salary = value


    @salary.deleter
    def salary(self):
        print("Deleting salary record...")
        del self._salary



e = employee('kirean', 45444)
print(e.salary)


e.salary = 50000
print(e.salary)

del e.salary