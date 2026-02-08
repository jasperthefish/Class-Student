# Write a program to create a class with name Student and perform the following tasks:
# Declare a variable grade 
# Print a sentence inside the class 
# Create an object of class student and see the output


class student:
    def __init__ (self, name, grade):
        self.name = name
        self.grade = grade
    def display(self):
        print(f"The student {self.name} has a grade of {self.grade}.")

s_name = str(input("Enter a student's name: "))
s_grade = int(input("Enter a student's grade level: "))

stu1 = student(s_name, s_grade)
stu1.display()

