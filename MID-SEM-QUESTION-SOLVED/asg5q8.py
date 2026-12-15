text = "Python"

# 1. Save as Fixed-Length String (padded with spaces to 20 characters)
fixed_text = text.ljust(20)
with open("fixed.txt", "w") as file:
    file.write(fixed_text)

# 2. Save as Variable-Length String (exact length of the string)
with open("variable.txt", "w") as file:
    file.write(text)

# 3. Read both files back and display their contents and byte sizes
with open("fixed.txt", "r") as file:
    fixed_read = file.read()

with open("variable.txt", "r") as file:
    var_read = file.read()

print(f"Fixed length storage: '{fixed_read}' ({len(fixed_read.encode('utf-8'))} bytes)")
print(f"Variable length storage: '{var_read}' ({len(var_read.encode('utf-8'))} bytes)")