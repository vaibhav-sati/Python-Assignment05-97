import os
import time

filename = "sample.txt"
if os.path.exists(filename):
    print("File name:", filename)
    print("Size:", os.path.getsize(filename), "bytes")
    print("Last modified:", time.ctime(os.path.getmtime(filename)))
    print("Is file:", os.path.isfile(filename))
    print("Is directory:", os.path.isdir(filename))
else:
    print("File does not exist.")
