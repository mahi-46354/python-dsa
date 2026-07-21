with open("file.txt","w") as file:
    file.write("Hello, World!")
with open("file.txt","r") as file:
    print(file.read())
with open("file.txt","a") as file:
    file.write("\nThis is an appended line.")