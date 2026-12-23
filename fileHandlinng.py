# file = open("student.txt","w")
# file.write("Pragati\n")
# file.write("Payal\n")
# file.write("Aditya")


# read mode

file = open("student.txt","r")

# content = file.read()
# print(content)
# print("hi")
# print("hellow")
# for line in file:
#     print(line.strip())

# print(file.readline().strip())
# print(file.readline().strip())

# lines = file.readlines()
# print(lines)


# append mode 

# file = open("student.txt","a")

# file.write("Ankit\n")

# file.close()
with open("student.txt","r") as file:
    content = file.read()
print(content)

