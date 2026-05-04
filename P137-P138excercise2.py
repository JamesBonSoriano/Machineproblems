# Exercise 2: Student Grades Analysis

# Initialize list with the exact grades from the expected output image
grades = [85, 92, 76, 88, 95, 79, 83, 90, 87, 91]

# Computations
average_grade = sum(grades) / len(grades)
highest_grade = max(grades)
lowest_grade = min(grades)

# Count students above average
above_average_count = 0
for grade in grades:
    if grade > average_grade:
        above_average_count += 1

# Display exactly as formatted in the Expected Output
print(f"Student Grades: {grades}")
print("--- Grade Analysis ---")
print(f"Average Grade: {average_grade:.2f}")
print(f"Highest Grade: {highest_grade}")
print(f"Lowest Grade: {lowest_grade}")
print("-------")
print(f"Number of Students Above Average: {above_average_count}")