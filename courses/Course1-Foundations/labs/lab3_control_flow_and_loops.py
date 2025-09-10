# Lab 3: Control Flow and Loops
# Course 1 - Foundations

# Student profile dictionary
student = {
    "name": "Abhishek",
    "age": 22,
    "is_student": True,
    "grades": [85, 90, 78, 92, 88, 95],
    "major": "Data Science"
}

print("Student Profile:", student)

# ---- Control Flow: Checking grade performance ----
def grade_performance(grade):
    if grade >= 90:
        return "Excellent"
    elif grade >= 80:
        return "Good"
    elif grade >= 70:
        return "Average"
    else:
        return "Needs Improvement"

print("\nGrade Performance:")
for g in student["grades"]:
    print(f"Grade {g}: {grade_performance(g)}")


# ---- While Loop Example ----
print("\nCounting up with while loop:")
count = 1
while count <= 5:
    print("Count:", count)
    count += 1


# ---- Error Handling Example ----
print("\nError Handling Demo:")
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed"

print("10 / 2 =", safe_divide(10, 2))
print("5 / 0 =", safe_divide(5, 0))


# ---- Final Summary ----
avg_grade = sum(student["grades"]) / len(student["grades"])
print(f"\nAverage Grade: {avg_grade:.2f}")
print(f"Overall Performance: {grade_performance(avg_grade)}")
