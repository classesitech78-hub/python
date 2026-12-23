def myfunc():
    print("hii from the funciton")

myfunc()
myfunc()

for i in range(5,11,2):
    print(i)
    myfunc()

def checkEvenODD(x):
    if x%2 == 0:
        print(x,"Even")
    else:
        print(x,"odd")

checkEvenODD(23)

for i in range(1,21):
    checkEvenODD(i)
    

def defoult_arg_fun(x,y= 80):
    print("x = ",x)
    print("y = ",y)

defoult_arg_fun(25)
defoult_arg_fun(67,89)

def fullname(fname,lname):
    print(fname, lname)


fullname("Himanshu","Patil")
fullname("Patil","Himanshu")

fullname(lname="Patil",fname="Himanshu")
fullname(fname="Himanshu",lname="Patil")

def f1():
    message = "Hii i  am learning nested function"
    def f2():
        print(message)
    f2()

f1()

def sqare(num):
    print("inside return type function")
    return num ** 2

sqare(12)
print(sqare(12))
res = sqare(13)
print(res)