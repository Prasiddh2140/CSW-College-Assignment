import re

def filter_emails(lst):
    pattern = r"^[a-zA-Z0-9][a-zA-Z0-9._]*@[a-zA-Z]+\.[a-zA-Z]{2,4}$"
    return [email for email in lst if re.match(pattern, email)]

# Testing with the given input
emails = ["student123@gmail.com", "teacher.name@soa.edu", "abc.xyz@abc.in", "xyz#12@abc.com", "bad@1n.com"]
print(filter_emails(emails))