import re

pattern = r"^[a-z]+[0-9]+$"

examples = ["abc123", "x9", "a1b2", "ABC123", "123abc", "abc"]

for item in examples:
    if re.match(pattern, item):
        print(f"{item} -> Pass")
    else:
        print(f"{item} -> Fail")