# Create the sample file first
with open("sample.txt", "w") as file:
    file.write("Hello Python World!")

# Open the file, read 10 characters, reset pointer with seek(0), and read all
with open("sample.txt", "r") as file:
    first_10 = file.read(10)
    print("First 10 characters:", first_10)

    # Move the file pointer back to index 0 (the beginning)
    file.seek(0)

    full_content = file.read()
    print("Full file contents after seek():", full_content)