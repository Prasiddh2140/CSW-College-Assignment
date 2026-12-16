# 2(a): Function to remove duplicate characters (preserving order) and shift vowels
def process_string(s):
    vowels = "aeiouAEIOU"
    seen = set()
    result = []

    for ch in s:
        if ch not in seen:
            seen.add(ch)
            if ch in vowels:
                result.append(chr(ord(ch) + 1))
            else:
                result.append(ch)

    return "".join(result)


# 2(b): Function to perform string operations on the modified string
def string_operations(modified_str):
    # Remove leading and trailing spaces
    stripped_str = modified_str.strip()

    # Separate the string into individual words
    words = stripped_str.split()

    # Combine the words into a single string using a hyphen (-)
    hyphenated_str = "-".join(words)

    # Characters of the string in reverse order
    reversed_str = modified_str[::-1]

    # Characters of the string in descending order
    descending_str = "".join(sorted(modified_str, reverse=True))

    return stripped_str, words, hyphenated_str, reversed_str, descending_str


# 2(c): main() function to accept input, call functions, and display labeled results
def main():
    user_input = input("Enter a string: ")

    modified_str = process_string(user_input)
    stripped_str, words, hyphenated_str, reversed_str, descending_str = string_operations(modified_str)

    print(f"Modified String: '{modified_str}'")
    print(f"Without Leading/Trailing Spaces: '{stripped_str}'")
    print(f"Individual Words: {words}")
    print(f"Hyphen-Separated Words: '{hyphenated_str}'")
    print(f"Reversed String: '{reversed_str}'")
    print(f"Characters in Descending Order: '{descending_str}'")


if __name__ == "__main__":
    main()