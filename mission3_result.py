n = int(input("Number of students: "))

if n <= 0:
    print("No students found.")
    exit()

total = 0
highest = -1
highest_name = ""
lowest = 101
lowest_name = ""
passed = 0
failed = 0
a_plus = 0

results = []

for i in range(n):
    name = input(f"\nStudent {i + 1} name: ")
    mark = int(input("Mark (0-100): "))

    while mark < 0 or mark > 100:
        print("Invalid mark. Enter a value between 0 and 100.")
        mark = int(input("Mark (0-100): "))

    if mark >= 80:
        grade = "A+"
        gpa = 5.00
        a_plus += 1
    elif mark >= 70:
        grade = "A"
        gpa = 4.00
    elif mark >= 60:
        grade = "A-"
        gpa = 3.50
    elif mark >= 50:
        grade = "B"
        gpa = 3.00
    elif mark >= 40:
        grade = "C"
        gpa = 2.00
    elif mark >= 33:
        grade = "D"
        gpa = 1.00
    else:
        grade = "F"
        gpa = 0.00

    if mark >= 33:
        passed += 1
    else:
        failed += 1

    total += mark

    if mark > highest:
        highest = mark
        highest_name = name

    if mark < lowest:
        lowest = mark
        lowest_name = name

    results.append((name, mark, grade, gpa))

print(f"\n{'Name':<12} {'Mark':<6} {'Grade':<7} {'GPA'}")
print("-" * 32)
for name, mark, grade, gpa in results:
    print(f"{name:<12} {mark:<6} {grade:<7} {gpa:.2f}")

avg = total / n

print("\n--- Summary ---")
print(f"Class Average : {avg:.2f}")
print(f"Highest       : {highest_name} ({highest})")
print(f"Lowest        : {lowest_name} ({lowest})")
print(f"Passed        : {passed}")
print(f"Failed        : {failed}")
print(f"Total A+      : {a_plus}")