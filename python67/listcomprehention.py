numbers = []
print(numbers)
for i in range(1,6):
    numbers.append(i)

print(numbers)

numbers1 = [i for i in range(1,6)]
print(numbers1)

numbers2 = [i* i for i in range(1,6)]
print(numbers2)

numbers3 = [i for i in range(1,11) if i%2 == 0]
print(numbers3)
numebrs4 = [i for i in range(1,11) if i %2 == 1]
print(numebrs4)

marks = [34,23,56,78,90,34,56,67,98]
print(marks)

passed = [i for i in marks if i >= 60]
print(passed)
failed = [i for i in marks if i < 60]
print(failed)

studentmarks = {
    "payal": 90,
    "lakshmi": 78,
    "suraj":89,
    "rishita": 67,
    "jass": 45,
    "sumit":23
}
print(studentmarks)

for name , marks in studentmarks.items():
    print(name,"->",marks)

passeddictin = {
    name:mark 
    for name,mark in studentmarks.items()
    if mark >70
}

print(passeddictin)