with open("aplus.txt", "a+") as file:
    file.write("\nAppended using a+ mode.")
    file.seek(0)
    print(file.read())
