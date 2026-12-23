import math

print(math.sqrt(36))
print(math.pow(3,4))
print(math.floor(4.5))
print(math.ceil(4.5))

print(math.factorial(5))

print(math.fabs(-34))
print(math.fabs(34))

print(math.gcd(4,20))
print(math.pi)
print(math.e)

import random

print(random.randint(1,100))
print(random.random())

colors = ["green","saffron","blue","red","yellow","aqua"]

print(random.choice(colors))

dice = random.randint(1,6)
print("you have rolled ",dice)

num1 = int(input("enter a number you want to find the factorial"))

def factorial(num):
    res = 1
    for i in range(1,num+1):
        res = res*i
    return res

result = factorial(num1)
print(result)