def validate_age(age):
    if age is None:
        return "Age missing"
    if age < 0:
        return "Invalid age"
    if age < 18:
        return "Minor"
    return "Adult"

ages = [20, 15, -1, None]

for age in ages:
    print(validate_age(age))
