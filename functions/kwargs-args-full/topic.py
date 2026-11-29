def sum(*nums):
    total =0
    for i in nums:
        total+=i

    return total

print(sum(1,2,3,4,5))

# now lets see kwargs

def student(name, roll, **optional):

    print("name:",name)
    print("roll:",roll)

    for key, val in optional.items():

        print(key,":",val)

student("shaurya", 2616400198, hobby ="gaming", city ="gumla")

