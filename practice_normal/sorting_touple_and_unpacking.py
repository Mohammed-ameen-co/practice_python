students = [
    ("Ravi", 85, 22),
    ("Anu", 92, 21),
    ("Sam", 85, 23)
]

sorted_student = sorted(students, key=lambda student:(-student[1],student[2]))

first,*rest=sorted_student
print(sorted_student)
print(first)
print()
print(rest)