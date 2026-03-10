# task 1-Tuple
students = (
    ("Askar", 18, 85),
    ("Asel", 19, 92),
    ("Nur", 17, 78),
    ("Aida", 18, 95)
)

max = 0
top_student = ""

for student in students:
    if student[2] > max:
        max = student[2]
        top_student = student[0]
print("Лучший ученик:", top_student, max)

total = 0
for student in students:
    total += student[2]

average = total / len(students)
print("Средняя оценка:", average)

above_average = []

for student in students:
    if student[2] > average:
        above_average.append(student[0])

above_average = tuple(above_average)
print("Выше среднего:", above_average)

# task 2-Dict

grades = {
    "Math": 5,
    "Physics": 3,
    "English": 4,
    "History": 2
}


total = sum(grades.values())
average = total / len(grades)

print("Средний балл:", average)

print("Предметы с оценкой ниже 4:")

for subject, grade in grades.items():
    if grade < 4:
        print(subject)

#task 3 - Set
math = {"Askar", "Asel", "Nur", "Aida"}
english = {"Asel", "Nur", "Timur", "Dana"}

both = math & english
print("Оба предмета:", both)

only_one = math ^ english
print("Только один предмет:", only_one)
