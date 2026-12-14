import re

def check_word(word):
    pattern = r"^c[aeiou][b-df-hj-np-tv-z]$"
    return bool(re.match(pattern, word))

# Testing with examples
print("cat ->", check_word("cat"))
print("cit ->", check_word("cit"))
print("cot ->", check_word("cot"))
print("cut ->", check_word("cut"))
print("caa ->", check_word("caa"))
print("cats ->", check_word("cats"))