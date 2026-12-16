import random

letters = "abcdefghijklmnopqrstuvwxyz"
n = 100

# Plain list of 26 zeros (index 0 = 'a', index 1 = 'b', ..., index 25 = 'z')
counts = [0] * 26

for _ in range(n):
    ch = random.choice(letters)
    # Convert character ('a'-'z') to list index (0-25) using ord()
    index = ord(ch) - ord("a")
    counts[index] += 1

print("Letter\tCount\tRelative Frequency")
print("----------------------------------")

for i in range(26):
    ch = chr(ord("a") + i)
    rel_freq = counts[i] / n
    print(ch, "\t", counts[i], "\t", round(rel_freq, 4))