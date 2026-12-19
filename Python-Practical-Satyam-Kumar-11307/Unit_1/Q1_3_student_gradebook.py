# Name: Satyam Kumar | Roll No: ERP-11307 | Unit: 1 | Question: 1.3
students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print(f"\nStudent {i + 1}")
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j + 1}: ")) for j in range(4))
    students.append((roll, name, marks))

results = []
subject_totals = [0, 0, 0, 0]
passed_all = 0

for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    if percentage >= 90: grade = "A"
    elif percentage >= 75: grade = "B"
    elif percentage >= 60: grade = "C"
    elif percentage >= 40: grade = "D"
    else: grade = "F"
    if all(mark >= 33 for mark in marks):
        passed_all += 1
    for j in range(4):
        subject_totals[j] += marks[j]
    results.append((roll, name, marks, total, percentage, grade))

print("\n--- STUDENT GRADEBOOK ---")
for item in results:
    print(f"Roll: {item[0]} | Name: {item[1]} | Total: {item[3]:.1f}/400 "
          f"| Percentage: {item[4]:.2f}% | Grade: {item[5]}")

if results:
    topper = max(results, key=lambda x: x[4])
    lowest = min(results, key=lambda x: x[4])
    print("\nClass topper:", topper[1], f"({topper[4]:.2f}%)")
    print("Lowest scorer:", lowest[1], f"({lowest[4]:.2f}%)")
    print("Subject-wise averages:",
          [round(total / len(students), 2) for total in subject_totals])
    print("Students passing all subjects:", passed_all)
    ranking = tuple(x[1] for x in sorted(results, key=lambda x: x[4], reverse=True))
    print("Ranked student names:", ranking)
