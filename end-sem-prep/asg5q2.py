try:
    with open("data.txt", "r")as file:
        content=file.read()
        print("File opened succesfully")
        print("contents of data.txt")
        print(content.strip())
except FileNotFoundError:
    print("Error: File not found")        
        