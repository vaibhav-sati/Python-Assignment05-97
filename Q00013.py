lines = ["Line 1\n", "Line 2\n", "Line 3\n", "Line 4\n"]
with open("multiple.txt", "w") as file:
    file.writelines(lines)
print("Lines written successfully.")
