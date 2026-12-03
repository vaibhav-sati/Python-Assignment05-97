word = input("Enter the word: ").lower()
count = 0
with open("sample.txt", "r") as file:
    content = file.read().lower()
    words = content.split()
    count = words.count(word)
print(f"The word '{word}' occurs {count} times.")
