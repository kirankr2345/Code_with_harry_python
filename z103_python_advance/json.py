# import json

# details  = {
#     "name" :'kiran',
#     "college" : 'ait',
#     "place" : 'tumakur'
# }

# y = json.loads(details)

# print(y["name"])
import json

# some JSON:
x =  '{ "name":"John", "age":30, "city":"New York"}'

# parse x:
y = json.dumps(x)

# the result is a Python dictionary:
print(y["age"])