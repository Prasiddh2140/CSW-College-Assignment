import random

n = 5000
expected = n / 10  # 500.0 expected hits per digit

# Plain list of 10 zeros to count digits 0 through 9
counts = [0] * 10

for _ in range(n):
    digit = random.randint(0, 9)
    counts[digit] += 1

print("Digit\tCount\tExpected\tRatio (Actual/Expected)")
print("-------------------------------------------------------")

for digit in range(10):
    ratio = counts[digit] / expected
    print(digit, "\t", counts[digit], "\t", expected, "\t\t", round(ratio, 4))