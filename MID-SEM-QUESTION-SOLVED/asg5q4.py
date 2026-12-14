# Create the sample input file first so the program can run directly
with open("sample.txt", "w") as file:
    file.write("Python is great.\nIt makes coding simple.")

# Read the file line by line and count lines, words, and characters
line_count = 0
word_count = 0
char_count = 0

with open("sample.txt", "r") as file:
    for line in file:
        line_count += 1
        word_count += len(line.split())
        char_count += len(line.rstrip("\n"))

print("Number of lines:", line_count)
print("Number of words:", word_count)
print("Number of characters:", char_count)