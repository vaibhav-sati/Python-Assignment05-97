with open("sample.txt", "r") as source:
    content = source.read()

with open("uppercase.txt", "w") as dest:
    dest.write(content.upper())

print("File converted to uppercase successfully.")
