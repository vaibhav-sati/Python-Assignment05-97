with open("sample.txt", "r") as file:
    print("Initial position:", file.tell())
    file.read(10)
    print("After reading 10 characters:", file.tell())
