def process_data(value):
    print(type(value))
    if value is None:
        return "No data received"
    return value * 2
print(process_data(10))
print(process_data(None))


def fun_name(test):
    if test == 10:
        return "its 10"
    return "its not 10"
print(fun_name(10))