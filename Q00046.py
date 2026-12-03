import os

path = input("Enter directory path: ")
files = os.listdir(path)
print("Files and folders:")
for f in files:
    print(f)
