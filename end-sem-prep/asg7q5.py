import random

students = ["John", "Riya", "Meera", "Amit", "Rahul", "Zara", "Sneha", "Kunal"]
teams = ["Team A", "Team B", "Team C", "Team D"]

# Randomly rearrange the list in place
random.shuffle(students)

# Pick pairs of 2 students using step=2 and assign to each team
for i in range(4):
    member1 = students[i * 2]
    member2 = students[i * 2 + 1]
    print(teams[i] + ":", member1 + ",", member2)