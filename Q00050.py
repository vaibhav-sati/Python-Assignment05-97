import os

# Create and write
file = open("temp.txt", "w")
file.write("This is a temporary file.")
file.close()

# Read
file = open("temp.txt", "r")
print("Content:", file.read())
file.close()

# Delete
os.remove("temp.txt")
print("File deleted successfully.")
