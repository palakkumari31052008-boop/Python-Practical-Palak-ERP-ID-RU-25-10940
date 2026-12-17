# Name: Palak Kumari
# ERP ID : RU-25-10940
# Unit: 1
# Question Number: 1.3

students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print("\nStudent", i + 1)
    roll_no = input("Enter roll number: ")
    name = input("Enter name: ")
    marks = tuple(float(input("Enter marks for subject " + str(j + 1) + ": ")) for j in range(4))
    students.append((roll_no, name, marks))

results = []
subject_totals = [0, 0, 0, 0]
passed_all = 0

for student in students:
    roll, name, marks = student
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
        passed_all += 1

    for j in range(4):
        subject_totals[j] += marks[j]

    results.append((name, total, percentage, grade))

print("\n----- STUDENT GRADEBOOK -----")
for name, total, percentage, grade in results:
    print(f"{name:15} Total: {total:6.1f}  Percentage: {percentage:6.2f}%  Grade: {grade}")

if results:
    topper = max(results, key=lambda item: item[2])
    lowest = min(results, key=lambda item: item[2])
    print("\nClass topper:", topper[0], "-", topper[2], "%")
    print("Lowest scorer:", lowest[0], "-", lowest[2], "%")

    print("\nSubject-wise averages:")
    for j, total in enumerate(subject_totals):
        print(f"Subject {j + 1}: {total / n:.2f}")

    ranked_names = tuple(item[0] for item in sorted(results, key=lambda item: item[2], reverse=True))
    print("Students passing all subjects:", passed_all)
    print("Ranked tuple:", ranked_names)
else:
    print("No student records entered.")
