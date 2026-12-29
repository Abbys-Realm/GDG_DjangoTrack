total = 0
file=open("numbers.txt", "r")
for i in file:
    try:
        number=int(i)
        total +=number
    except ValueError:
        continue
file.close()
print("Sum =", total)