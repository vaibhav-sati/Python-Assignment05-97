with open("sample.txt", "r") as file:
    file.seek(10)         # Start reading from position 10
    print(file.read())
