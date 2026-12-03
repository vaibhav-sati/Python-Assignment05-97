upper = lower = 0
with open("sample.txt", "r") as file:
    content = file.read()
    for char in content:
        if char.isupper():
            upper += 1
        elif char.islower():
            lower += 1
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
