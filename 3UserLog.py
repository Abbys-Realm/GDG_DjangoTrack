file=open("log.txt", "a")
file.write("User logged in\n")
file.close()
file=open("log.txt", "r")
user = file.read()

print(user)

file.close()