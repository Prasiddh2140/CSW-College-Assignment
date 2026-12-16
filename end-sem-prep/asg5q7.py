import struct

numbers = [10, 20, 30, 40, 50]

# 1. Write the integers into a binary file ('wb' = write binary)
with open("numbers.bin", "wb") as file:
    # Pack 5 integers ('5i') into binary bytes
    packed_data = struct.pack("5i", *numbers)
    file.write(packed_data)

print("Integers written to binary file successfully.")

# 2. Read the binary data back ('rb' = read binary) and unpack it
with open("numbers.bin", "rb") as file:
    binary_data = file.read()
    # Unpack returns a tuple, so convert it back to a list
    unpacked_numbers = list(struct.unpack("5i", binary_data))

print("Integers read from file:", unpacked_numbers)