with open("wplus.txt", "w+") as file:
    file.write("Hello from w+ mode.")
    file.seek(0)          # Move pointer to beginning
    print(file.read())
