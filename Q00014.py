text = input("Enter the text to store: ")
with open("user_text.txt", "w") as file:
    file.write(text)
print("Text stored successfully.")
