scores = {
    "Abby": 85,
    "Abebe": 92,
    "Sami": 78
}
name = input("Enter student name: ")
try:
    print(scores[name])
except KeyError:
    print("Student not found!")