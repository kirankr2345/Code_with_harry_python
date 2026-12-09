from collections import Counter

set = [1,1,1,3,43,4,5,5,6,6,]
res = Counter(set)
print(res)

from collections import defaultdict

grouped_dict = defaultdict(list)
grouped_dict['fruit'].append('banana')
grouped_dict['fruit'].append('apple')
print(grouped_dict)


from collections import deque

test = deque(['center'])
test.append('right')
test.appendleft('left')
print(test)
