word = input("Enter the word to search: ").lower()
with open("sample.txt", "r") as file:
    content = file.read().lower()
    if word in content:
        print(f"The word '{word}' exists in the file.")
    else:
        print(f"The word '{word}' does not exist in the file.")
