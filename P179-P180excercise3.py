# Exercise 3: Student Records and Average Grade

# Get the number of students
num_students = int(input("Enter the number of students: "))

student_records = {}
total_grade = 0.0

# Collect names and grades
for i in range(1, num_students + 1):
    name = input(f"Enter name of student {i}: ")
    grade = float(input(f"Enter grade for {name}: "))

    student_records[name] = grade
    total_grade += grade

# Display Student Records
print("-------")
print("Student Records:")
for name, grade in student_records.items():
    print(f"{name}: {grade}")

# Compute and display the average grade (as requested in the instructions)
if num_students > 0:
    average = total_grade / num_students
    print(f"Average Grade: {average}")