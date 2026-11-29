# here we are gonna create a file manager in python

# we are gonna have the following functions in it

import os

def viewFiles():

    files = os.listdir()
    for file in files:
        print(file)

def createFile(filename):
    file = open(filename, 'x')
    file.close()


def readFile(filename):

    try:
        file = open(filename, 'r')
        content = file.read()
        print(content)
        file.close()
    except:
        print("File not found")

def writeFile(filename):

    try:
        file = open(filename, 'w')
        content = input("Enter here: ")
        file.write(content)
        file.close()

    except:
        print("File not found")
    

def modifyFile(filename):


    try:

        file = open(filename, 'a')
        content = input("enter here: ")
        file.close()

    except:
        print("File not found")

    

def deleteFile(filename):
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
    print("6. Exit")

    choice = input("Enter your choice: ")

    