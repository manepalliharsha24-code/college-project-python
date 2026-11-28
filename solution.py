# Student Marks Matrix Analysis
students = ["Asha", "Balu", "Chitra", "Deepak"]
subjects = ["Python", "Maths", "English"]
marks = [
    [88, 76, 91],
    [65, 58, 72],
    [92, 89, 95],
    [45, 52, 60]
]

print("STUDENT MARKS MATRIX")
for row in marks:
    print(row)

totals = []
for row in marks:
    totals.append(sum(row))

top_index = totals.index(max(totals))
print("\nSTUDENT TOTALS")
for index in range(len(students)):
    average = totals[index] / len(subjects)
    print(students[index], "Total:", totals[index],
          "Average:", round(average, 2))

print("\nSUBJECT AVERAGES")
for column in range(len(subjects)):
    column_total = 0
    for row in range(len(marks)):
        column_total = column_total + marks[row][column]
    average = column_total / len(students)
    print(subjects[column], ":", round(average, 2))
    if average < 50:
        print("Warning: Low average in", subjects[column])

print("\nTOP PERFORMER:", students[top_index],
      "with", totals[top_index], "marks")
