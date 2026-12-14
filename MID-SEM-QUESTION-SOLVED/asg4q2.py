import re

def verify_passwd(s):
    # Rule 1 & 2: At least 8 chars long, and ONLY allowed characters
    p1 = r"^[a-zA-Z0-9@#$%^&*!]{8,}$"
    
    # Rule 3: At least one digit
    p2 = r"[0-9]"
    
    # Rule 4: At least one letter (uppercase or lowercase)
    p3 = r"[a-zA-Z]"
    
    # Rule 5: At least one special character from the allowed set
    p4 = r"[@#$%^&*!]"
    
    # Combine all four regex checks using logical 'and'
    if re.search(p1, s) and re.search(p2, s) and re.search(p3, s) and re.search(p4, s):
        return True
    else:
        return False

# Testing the function with sample passwords
test_passwords = ["Pass@123", "weakpass", "12345678", "Pass1234", "Pa@1", "Pass 123@"]

for pwd in test_passwords:
    print(f"{pwd} -> {verify_passwd(pwd)}")