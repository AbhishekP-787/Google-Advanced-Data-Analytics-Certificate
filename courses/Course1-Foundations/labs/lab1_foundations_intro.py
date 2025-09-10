"""
Course 1 - Foundations of Data Science
Lab 1: Introduction to Python
---------------------------------
This lab introduces basic Python concepts:
- Variables and data types
- Lists and indexing
- Loops and conditionals
- Functions
"""

# -------------------------------
# Variables and data types
# -------------------------------
name = "Abhishek"
age = 22
is_student = True

print("Name:", name)
print("Age:", age)
print("Is Student:", is_student)

# -------------------------------
# Lists and indexing
# -------------------------------
grades = [85, 90, 78, 92, 88]
print("\nGrades:", grades)
print("First grade:", grades[0])
print("Last grade:", grades[-1])

# Add a new grade
grades.append(95)
print("Updated grades:", grades)

# -------------------------------
# Loops and conditionals
# -------------------------------
print("\nLooping through grades:")
for grade in grades:
    if grade >= 90:
        print(grade, "- Excellent")
    elif grade >= 80:
        print(grade, "- Good")
    else:
        print(grade, "- Needs Improvement")

# -------------------------------
# Functions
# -------------------------------
def calculate_average(numbers):
    return sum(numbers) / len(numbers)

average_grade = calculate_average(grades)
print("\nAverage grade:", average_grade)
