import os

os.rename("old.txt", "new.txt")

with open("new.txt", "r") as file:
    print(file.read())
