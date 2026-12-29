def get_grade(Sgrades,Sname):
    try:
        return Sgrades[Sname]

    except KeyError:
        return "Student not found in the system"

Sgrades = {
    "Nahom":85,
    "Abby":92,
    "yeab":78
}

print(get_grade(Sgrades,"Abby"))
print(get_grade(Sgrades,"Abebe"))