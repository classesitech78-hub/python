class Student:
    
    def __init__(self,name1,marks,age):
        self.__name = name1
        self.age = age
        self.marks = marks
    
    def showDetails(self):
        print("My name is : ",self.__name)
        print("My age is: ",self.age)
        print("My marks is: ",self.marks)

    def checkRes(self):
        if self.marks >50:
            print("student is passed and got",self.marks," marks")
        else:
            print("Your are failed and you got ",self.marks, " marks")

    def getName(self):
        print(self.__name)
    
    def setName(self,name):
        self.__name = name



student1 = Student("dhrusti",90,18)
# print(student1.__name)
student1.getName()
print(student1.marks)
print(student1.age)
student1.showDetails()
student1.checkRes()

student1.setName("rishita")
student1.getName()