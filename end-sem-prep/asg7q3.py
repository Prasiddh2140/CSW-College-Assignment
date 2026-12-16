import random

rolls = 10000

# Create a dictionary with keys 2 to 12 initialized to 0
counts = {total: 0 for total in range(2, 13)}

for _ in range(rolls):
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    total = die1 + die2
    counts[total] += 1

print(f"{'Sum':<6} {'Count':<10} {'Probability'}")
print("-" * 30)

for total in range(2, 13):
    prob = counts[total] / rolls
    print(f"{total:<6} {counts[total]:<10} {prob:.4f}")