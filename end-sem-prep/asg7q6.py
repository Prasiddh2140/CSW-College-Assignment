import random

def spin_wheel(spins=2000):
    # Plain list of 7 zeros (index 0 unused; indices 1 to 6 store segment counts)
    counts = [0] * 7

    for _ in range(spins):
        segment = random.randint(1, 6)
        counts[segment] += 1

    print("Segment\tCount\tProbability")
    print("---------------------------")

    for seg in range(1, 7):
        prob = counts[seg] / spins
        print(seg, "\t", counts[seg], "\t", round(prob, 4))

    # Extract only valid segment counts (segments 1 to 6) to find max and min
    valid_counts = counts[1:]
    highest_seg = valid_counts.index(max(valid_counts)) + 1
    lowest_seg = valid_counts.index(min(valid_counts)) + 1

    print("---------------------------")
    print("Highest appearance: Segment", highest_seg, "(Count:", counts[highest_seg], ")")
    print("Lowest appearance: Segment", lowest_seg, "(Count:", counts[lowest_seg], ")")

spin_wheel()