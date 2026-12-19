# Name: Komal Singh
# ERP ID: RU-25-10692
# Unit: 1
# Question: 1.3 - Immutable Student Gradebook Analytics

students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print("\nStudent", i + 1)
    roll_no = input("Enter student roll number: ")
    name = input("Enter student name: ")
    marks = tuple(float(input("Enter marks for subject " + str(j + 1) + ": "))
                  for j in range(4))
    students.append((roll_no, name, marks))

# Store all student records as a nested tuple (immutable structure).
students = tuple(students)

results = []
subject_totals = [0, 0, 0, 0]
pass_all_count = 0

for roll_no, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    if all(mark >= 40 for mark in marks):
        pass_all_count += 1

    for j in range(4):
        subject_totals[j] += marks[j]

    results.append((roll_no, name, marks, total, percentage, grade))

print("\n--- STUDENT GRADEBOOK ---")
for roll_no, name, marks, total, percentage, grade in results:
    print(f"{roll_no} | {name} | Marks: {marks} | Total: {total:.2f} | "
          f"Percentage: {percentage:.2f}% | Grade: {grade}")

topper = max(results, key=lambda item: item[4])
lowest = min(results, key=lambda item: item[4])
print("\nClass topper:", topper[1], "-", f"{topper[4]:.2f}%")
print("Lowest scorer:", lowest[1], "-", f"{lowest[4]:.2f}%")

if n > 0:
    averages = tuple(total / n for total in subject_totals)
    print("Subject-wise averages:", averages)
else:
    print("No students were entered.")

print("Students passing all subjects:", pass_all_count)
ranked_names = tuple(item[1] for item in sorted(results, key=lambda item: item[4], reverse=True))
print("Ranked student names:", ranked_names)
