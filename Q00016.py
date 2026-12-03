
with open("demo.txt", "w") as file:
    file.write("This is written using write mode.\n")
with open("demo.txt", "a") as file:
    file.write("This is written using append mode.\n")

print("Check the content of demo.txt")
