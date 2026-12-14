try:
    with open("diary.txt", "r") as file:
        content = file.read()
        print("Contents of diary.txt:")
        print(content.strip())

except FileNotFoundError:
    print("File not found. Please check the name.")