list = [2,4,5,6,7,8]

# square_list = []
# for i in list:
#     square_list.append(i*i)

##or
# square_list = [i*i for i in list]

# print(square_list)


# even = [x for x in range(10) if x % 2 ==0]
# print(even)

# result = ['even' if x % 2 == 0 else 'odd' for x in range(10)]
# print(result)

num = [x*x for x in range(10)]
num1 = (x*x for x in range(10))

print(num)
for i in num1:
    print(i)