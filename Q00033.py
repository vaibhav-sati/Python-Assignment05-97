digits = special = 0
with open("sample.txt", "r") as file:
    content = file.read()
    for char in content:
        if char.isdigit():
            digits += 1
        elif not char.isalnum() and not char.isspace():
            special += 1
print("Digits:", digits)
print("Special characters:", special)
