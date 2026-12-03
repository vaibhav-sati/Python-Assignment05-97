with open("sample.txt", "r") as source:
    content = source.read()

with open("reversed.txt", "w") as dest:
    dest.write(content[::-1])

print("Content written in reverse character order.")
