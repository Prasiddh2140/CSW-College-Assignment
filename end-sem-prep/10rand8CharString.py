import random

letters = "abcdefghijklmnopqrstuvwxyz"

for i in range(1, 11):
    random_str = ""
    for _ in range(8):
        random_str += random.choice(letters)
    print(f"String {i}: {random_str}")