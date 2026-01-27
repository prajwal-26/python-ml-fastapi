# Sample API payload
users = [
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 17},
    {"name": "Charlie", "age": None},
]

for user in users:
    age = user.get("age")
    print(age)
    if age is None:
        print(f"{user['name']} age missing")
    elif age < 18:
        print(f"{user['name']} is a minor")
    else:
        print(f"{user['name']} is an adult")
