#read

with open("data.txt", "r") as f:
    content = f.read()

#write

with open("output.txt", "w") as f:
    f.write("Hello ML")
