


try:
    a = 100
    b = int(input("enter a number you divide with"))
    print(a/b)
except ZeroDivisionError:
    print("you can not divide  a number with zero")
except ValueError:
    print("Invalid input")
else:
    print("i will excecute when there is no error")
finally:
    print("i will excecute either error is there or not")

print(" hi after exception")
print(" i am second line affter exception")