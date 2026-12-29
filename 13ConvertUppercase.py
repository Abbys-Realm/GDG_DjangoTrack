try:
    file = open("message.txt", "r")
    content = file.read()
    print(content.upper())
    file.close()
except FileNotFoundError:
    print("File not found!")