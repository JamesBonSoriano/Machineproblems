# 3. Create a python program that stores 5 student records as tuples (name, course, grade)
# and display student whose grade is 85 above.

students = [
    ("Bel", "BSIT", 90),
    ("Bryan", "BSCS", 82),
    ("Nica", "BSIS", 88),
    ("David", "BSIT", 76),
    ("Ella", "BSEMC", 91)
]

print("Students with grades >= 85:\n")

for student in students:
    # Unpack the tuple for easy readability
    name, course, grade = student

    if grade >= 85:
        print(f"Name: {name}, Course: {course}, Grade: {grade}")