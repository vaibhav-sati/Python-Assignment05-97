import os

filename = "sample.txt"
if os.path.exists(filename):
    print("File exists.")
    print("Size:", os.path.getsize(filename), "bytes")
else:
    print("File does not exist.")
