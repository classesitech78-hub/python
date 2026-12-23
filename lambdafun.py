def ceckEven(x):
    if x % 2== 0:
        print("Even")
    else:
        print("odd")

ceckEven(23)

square = lambda x:x*x

add = lambda a,b: a+b

print(add(12,13))

print(square(9))

check = lambda x: "even" if x%2 == 0 else "odd"

a = check(44)
print(a)
print(check(44))

number= [1,2,3,4]

res = list(map(lambda x: x*3 , number))
print(res)
res1 = list(map(square,number))
print(res1)