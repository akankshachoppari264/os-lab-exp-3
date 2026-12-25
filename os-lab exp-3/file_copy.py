import os

source = "input.txt"
destination = "output.txt"

with open(source, "r") as f:
    data = f.read()

with open(destination, "w") as f:
    f.write(data)

print("File copied successfully!")