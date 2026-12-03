with open("sample.txt", "r+") as file:
    print("Current content:")
    print(file.read())
    file.write("\nNew text added using r+ mode.")
print("Text added using r+ mode.")
