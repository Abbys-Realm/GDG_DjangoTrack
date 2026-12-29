sentence=input("Enter a sentence: ")
words=sentence.split()
frequency = {}
for i in words:
    if i in frequency:
        frequency[i] += 1
    else:
        frequency[i] = 1

print(frequency)