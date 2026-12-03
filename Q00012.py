names = ["Rahul", "Priya", "Amit", "Sneha", "Vikram"]
with open("students.txt", "w") as file:
    for name in names:
        file.write(name + "\n")
print("Student names written successfully.")
