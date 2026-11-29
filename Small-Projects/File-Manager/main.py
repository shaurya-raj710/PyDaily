# here we are gonna create a file manager in python

# we are gonna have the following functions in it

import os

def viewFiles():

    files = os.listdir()
    for file in files:
        print(file)

def createFile():

    filename = input("enter the filename : ")

    
    file = open(filename, 'x')
    file.close()


def readFile():

    filename = input("Enter the file you wanna read ")

    try:
        file = open(filename, 'r')
        content = file.read()
        print(content)
        file.close()
    except:
        print("File not found")

def writeFile():

    filename = input("Enter the filename")

    try:
        file = open(filename, 'w')
        content = input("Enter here: ")
        file.write(content)
        file.close()

    except:
        print("File not found")
    

def modifyFile():

    filename = input("enter the filename")


    try:

        file = open(filename, 'a')
        content = input("enter here: ")
        file.write(content + "\n")
        file.close()

    except:
        print("File not found")

    

def deleteFile():

    filename = input("Enter the filename: ")
    try:
        os.remove(filename)

    except FileNotFoundError:
        print("File not available")

running = True

while running:

    print("Enter the Choice")
    print("1. View Files")
    print("2. Create File")
    print("3. Read File")
    print("4. Modify File")
    print("5. Delete File")
    print("6. Write File")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice ==1:
        viewFiles()

    elif choice == 2:
        
        createFile()

    elif choice == 3:
        readFile()

    elif choice ==4:
        modifyFile()

    elif choice ==5:
        deleteFile()

    elif choice ==6:
        writeFile()
    elif choice ==7:
        running = False
    else:
        print("invalid input")

