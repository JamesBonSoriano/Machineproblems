class Student:
    def __init__(self, name, g1, g2, g3):
        # a.1 Create attributes: name, g1, g2, g3
        self.name = name
        self.g1 = g1
        self.g2 = g2
        self.g3 = g3

    def average(self):
        # a.2 Compute the average of the three grades
        return (self.g1 + self.g2 + self.g3) / 3

    def display_info(self):
        # a.3 Show student details
        print(f"Student Name: {self.name}")
        print(f"Grades: {self.g1}, {self.g2}, {self.g3}")
        print(f"Average: {self.average():.2f}")
        print("-" * 20)

# a.4 Create two student objects and display their info and average
if __name__ == "__main__":
    print("--- EXERCISE 1: STUDENT GRADES ---")
    student1 = Student("Alice Smith", 88, 92, 85)
    student2 = Student("Bob Johnson", 75, 80, 78)

    student1.display_info()
    student2.display_info()