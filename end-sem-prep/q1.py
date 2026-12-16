# 1(a): Define functions to calculate HRA, DA, and Gross Salary
def hra(basic_salary):
    return 0.20 * basic_salary


def da(basic_salary):
    return 0.10 * basic_salary


def calculate_salary(basic_salary):
    return basic_salary + hra(basic_salary) + da(basic_salary)


# Variables for 1(b) and 1(c)
total_gross_salary = 0
high_count = 0
medium_count = 0
low_count = 0

# 1(b): Loop to accept basic salaries of 5 employees
for i in range(1, 6):
    basic_salary = float(input(f"Enter basic salary for employee {i}: "))
    gross_salary = calculate_salary(basic_salary)
    total_gross_salary += gross_salary

    # Classify employee based on gross salary
    if gross_salary >= 70000:
        category = "High"
        high_count += 1
    elif 40000 <= gross_salary <= 69999:
        category = "Medium"
        medium_count += 1
    else:
        category = "Low"
        low_count += 1

    print(f"Employee {i} -> Basic Salary: {basic_salary:.2f}, Gross Salary: {gross_salary:.2f}, Category: {category}\n")

# Display total gross salary of all 5 employees
print(f"Total Gross Salary of all 5 employees: {total_gross_salary:.2f}")

# 1(c): Display category counts and store them in a dictionary
print(f"High category employees: {high_count}")
print(f"Medium category employees: {medium_count}")
print(f"Low category employees: {low_count}")

salary_categories = {
    "High": high_count,
    "Medium": medium_count,
    "Low": low_count
}

print("Salary Category Dictionary:", salary_categories)