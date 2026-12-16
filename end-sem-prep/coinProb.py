import random

tosses = 1000
heads = 0
tails = 0

for _ in range(tosses):
    result = random.choice(["H", "T"])
    if result == "H":
        heads += 1
    else:
        tails += 1

prob_heads = heads / tosses
prob_tails = tails / tosses

print(f"Total Tosses: {tosses}")
print(f"Heads: {heads} (Probability: {prob_heads:.4f})")
print(f"Tails: {tails} (Probability: {prob_tails:.4f})")