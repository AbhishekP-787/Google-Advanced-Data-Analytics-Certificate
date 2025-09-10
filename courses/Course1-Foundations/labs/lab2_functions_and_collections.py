# Lab 2: Functions and Collections
# Author: Abhishek
# Course 1 - Foundations of Data Analytics

# --- Part 1: Functions ---

# Define a function to calculate average
def calculate_average(grades):
    return sum(grades) / len(grades)

# Define a function to assign letter grades
def get_letter_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


# --- Part 2: Dictionaries ---

# Dictionary with student information
student = {
    "name": "Abhishek",
    "age": 22,
    "is_student": True,
    "grades": [85, 90, 78, 92, 88, 95]
}

print("Student Info:", student)

# Add a new key-value pair
student["major"] = "Data Science"
print("Updated Student Info:", student)


# --- Part 3: Using Functions with Dictionaries ---

grades = student["grades"]

# Calculate average and letter grade
avg = calculate_average(grades)
letter = get_letter_grade(avg)

print(f"\nAverage score: {avg:.2f}")
print(f"Letter grade: {letter}")


# --- Part 4: Tuples ---

# Create a tuple of courses
courses = ("Math", "Statistics", "Programming", "Machine Learning")

print("\nCourses tuple:", courses)
print("First course:", courses[0])
print("Last course:", courses[-1])

# Loop through courses
print("\nCourse List:")
for c in courses:
    print("-", c)
