import json

data = {
    "name": "Kiran",
    "age": 22
}

json_data = json.dumps(data)

print(json_data)