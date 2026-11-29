import os

def createFile(filename):

    try:
        file = open(filename,'x')
        print("------------------File has been created-----------------------")
        file.close()

    except FileExistsError:
        print("This file already exists")



def writeFile(filename):

    file=open(filename,'w')
    cont = input("Enter the content: ")
    file.write(cont)
    print("--------------File successfully updated----------------")

    file.close()

def viewFiles():
    files=os.listdir()
    for file in files:
        print(file)

def deleteFile(filename):
    try:
        os.remove(filename)
        print("-----------------File successfully removed---------------------")

    except FileNotFoundError:
        print("File not found")

def readFile(filename):
    try:
        file = open(filename, 'r')
        content = file.read()
        print(content)

    except FileNotFoundError:
        print("-----------File Does not Exists-------------")


createFile('hello.txt')
writeFile('hello.txt')
viewFiles()

run = True

while run:

    print("Choose The Operation")
    print("1. View Files")
    print("2. Create File")
    print("3. Write File")
    print("4. Read File")
    print("5. Delete File")
    print("6. Exit")

    option = int(input("enter here: "))

    