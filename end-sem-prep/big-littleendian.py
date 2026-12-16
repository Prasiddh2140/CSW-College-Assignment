import struct
num = 1025
# Pack as 2-byte unsigned short ('H') in Little Endian ('<') and Big Endian ('>')
little_endian_bytes = struct.pack("<H", num)
big_endian_bytes = struct.pack(">H", num)
with open("little_endian.bin", "wb") as file:
    file.write(little_endian_bytes)

with open("big_endian.bin", "wb") as file:
    file.write(big_endian_bytes)

with open("little_endian.bin", "rb") as file:
    print("Little Endian:", file.read())

with open("big_endian.bin", "rb") as file:
    print("Big Endian:", file.read())
    