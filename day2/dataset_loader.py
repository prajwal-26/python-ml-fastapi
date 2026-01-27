import json

users = [
    {"name": "Alice", "score": 80},
    {"name": "Bob", "score": 45}
]

with open("users.json", "w") as f:
    json.dump(users, f)

with open("users.json", "r") as f:
    loaded_users = json.load(f)

print(loaded_users)
