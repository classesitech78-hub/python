def square(x):
    return x*x

print(square(5))

square1 = lambda x:x*x
print(square1(4))

def add(a,b):
    return a +b

print(add(12,13))

add1 = lambda a,b:a+b
print(add1(13,14))

check = lambda x: "even " if x%2 == 0 else "Odd"

print(check(23))
print(check(12))

# map function

numbers = [1,2,3,4,5,6]

print(numbers)

res = map(lambda x : x * x , numbers)
print(list(res))

res1 = list(map(square1,numbers))
print(res1)
res2 = list(map(square,numbers))
print(res2)

resf = filter(lambda x: x%2 == 0,numbers)
print(list(resf))

resf1 = filter(lambda x: x%2 == 1,numbers)
print(list(resf1))

marks = [34,23,67,78,45,43,12,23]
print(marks)
passed = list(filter(lambda x : x>= 35,marks))
print(passed)

failed = list(filter(lambda x : x < 35,marks))
print(failed)


from functools import reduce

sum = reduce(lambda a,b: a + b , marks)
print(sum)

pro = reduce(lambda a,b: a * b , marks)
print(pro)