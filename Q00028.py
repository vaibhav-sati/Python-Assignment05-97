with open("sample.txt", "r") as file:
    file.seek(5)          # Move pointer to 5th byte
    print(file.read())
