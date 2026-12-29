sales=[]

file=open("sales.txt","r")
for i in file:
    try:
        num=int(line)
        sales.append(num)

    except ValueError:
        continue
file.close()
total = sum(sales)
print("Valid sales:", sales)
print("Total sales:", total)