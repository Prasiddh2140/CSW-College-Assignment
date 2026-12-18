# (a) Merge two sorted numeric strings using the two-pointer method (without sorted())
def sorted_merge(s1, s2):
    i = 0
    j = 0
    result = []
    while i < len(s1) and j < len(s2):
        if s1[i] <= s2[j]:
            result.append(s1[i])
            i += 1
        else:
            result.append(s2[j])
            j += 1
    while i < len(s1):
        result.append(s1[i])
        i += 1
    while j < len(s2):
        result.append(s2[j])
        j += 1
    return "".join(result)

# (b) Remove all occurrences of digit d from string s and return updated string + count
def remove_d(s, d):
    updated = []
    count = 0
    for ch in s:
        if ch == d:
            count += 1
        else:
            updated.append(ch)
    return "".join(updated), count

# (c) Main program: input, validate, call sorted_merge() and remove_d()
s1 = input("Enter first sorted numeric string: ")
s2 = input("Enter second sorted numeric string: ")
d = input("Enter a single digit to remove: ")

if not (s1.isdigit() and s2.isdigit() and d.isdigit() and len(d) == 1):
    print("Error: Inputs must contain only digits, and d must be a single digit.")
else:
    merged = sorted_merge(s1, s2)
    updated_str, removed_count = remove_d(merged, d)
    print("Merged string:", merged)
    print("Updated string:", updated_str)
    print("Count of removed digits:", removed_count)