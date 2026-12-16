poem = """Roses are red,
Violets are blue,
Python is fun,
And so are you."""

# 1. Write the poem into poem.txt using 'with' (auto-closes on exit)
with open("poem.txt", "w") as file:
    file.write(poem)

print("Poem written to file successfully.")

# 2. Reopen in read mode and print line by line
print("Reading back from poem.txt:")
with open("poem.txt", "r") as file:
    for line in file:
        print(line.strip())