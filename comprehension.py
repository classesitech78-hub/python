numbers = []
print(numbers)
for i in range(1,6):
    numbers.append(i)

print(numbers)

numbers1= [i for i in range(1,6)]
print(numbers1)

numbers2 = [i*i for i in range(1,6)]
print(numbers2)

numbers3 = [i for i in range(1,11) if i%2 == 1]
print(numbers3)

marks = [23,34,56,45,78,67,90,96]

passed = [i for i in  marks if i > 50]
print(passed)

marks1 = {
    "rishi": 90,
    "jas":56,
    "james":98,
    "rohit":59
}

print(marks1)

for name ,marks in marks1.items():
    print(name,"->",marks)

passed_student = {
    name : marks
    for name ,marks in marks1.items()
    if marks > 60
}

print(passed_student)