try:
    with open("student.txt","r") as file:
        # file.write("trisha\n")
        # file.write("riyas\n")
        # file.write("payal")
        content = file.read()

    print(content)


except FileNotFoundError:
    print("file does not exists")