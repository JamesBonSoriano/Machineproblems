# Exercise 2: Student Enrollment Operations

course_a = {'Roel', 'Beth', 'Joms', 'Abel'}
course_b = {'Bryce', 'Monica', 'Aeron', 'Mike'}

print(f"Course A students: {course_a}")
print(f"Course B students: {course_b}\n")

# a. Students enrolled in both courses (Intersection)
both_courses = course_a.intersection(course_b)

# b. Students enrolled only in one course (Symmetric Difference)
only_one_course = course_a.symmetric_difference(course_b)

# c. Total unique students (Union)
total_unique = course_a.union(course_b)

print(f"Students in both courses: {both_courses}")
print(f"Students in only one course: {only_one_course}")
print(f"Total unique students: {total_unique}")