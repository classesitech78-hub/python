class Student:

    def __init__(self,name,age,marks):
        self.__name = name
        self.age = age
        self.marks = marks

    def getName(self):
        print(self.__name)


s1 = Student("Anisha",21,90)
print(s1.marks)
print(s1.age)
# print(s1.name)

s1.getName()