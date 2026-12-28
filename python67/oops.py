# class Animal:

#     def eat(self):
#         print("animal is eating")

#     def sound(self):
#         print("animal makes sound")


# class Dog(Animal):
#     def bark(self):
#         print("dog is barking..")


# dog =Dog()

# dog.bark()
# dog.eat()
# dog.sound()


# class Person:
#     def __init__(self,name):
#         self.name = name

#     def getName(self):
#         print("Name is : ",self.name)



# class Student(Person):

#     def __init__(self, name,marks,age):
#         super().__init__(name)
#         self.marks = marks
#         self.age = age

#     def getMarks(self):
#         print("Marks is : ",self.marks)
#     def getAge(self):
#         print("Age is :",self.age)

#     def printfun(self):
#         super().getName()


# st = Student("Amit",87,22)

# st.getAge()
# st.getMarks()
# st.getName()
# st.printfun()

# class Cow:
#     def sound(self):
#         print("cow is moo")

# class Cat:
#     def sound(self):
#         print("cat is noising..")

# animals = [Cow(),Cat()]

# animals[0].sound()
# animals[1].sound()

class Parent:
    def Qualification(self):
        print("good qualified")

class Child(Parent):
    def Qualification(self):
        print("Not qualified")

c1 = Child()
c1.Qualification()
p1 = Parent()
p1.Qualification()
p2 = Child()
p2.Qualification()