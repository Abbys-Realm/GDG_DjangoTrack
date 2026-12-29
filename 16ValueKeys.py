grades = {
    "Abby": "A",
    "Kebede": "B",
    "Musa": "A"
}
NewGrades= {}
for name, grade in grades.items():
    if grade in NewGrades:
        NewGrades[grade].append(name)
    else:
        NewGrades[grade] = [name]
print(NewGrades)