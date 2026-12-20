students = []

n = int(input("Enter number of students: "))

for i in range(n):
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")

    m1 = int(input("Enter Subject 1 marks: "))
    m2 = int(input("Enter Subject 2 marks: "))
    m3 = int(input("Enter Subject 3 marks: "))
    m4 = int(input("Enter Subject 4 marks: "))

    students.append((roll, name, (m1, m2, m3, m4)))

print("\n--- Student Result ---")

results = []

for s in students:
    roll, name, marks = s

    total = sum(marks)
    percentage = total / 4

    if percentage >= 80:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 40:
        grade = "C"
    else:
        grade = "F"

    results.append((name, percentage, grade))

    print("\nName:", name)
    print("Total:", total)
    print("Percentage:", percentage)
    print("Grade:", grade)

print("\nClass Topper:", max(results, key=lambda x: x[1])[0])
print("Lowest Scorer:", min(results, key=lambda x: x[1])[0])

print("\nRanked Students:")
for student in sorted(results, key=lambda x: x[1], reverse=True):
    print(student)