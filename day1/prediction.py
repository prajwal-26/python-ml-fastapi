def predict(value):
    try:
        return value * 2
    except TypeError:
        return "Invalid input type"

print(predict(10))
print(predict("abc"))
