# create a function that applies 10% discount on every element of list

def dist(list):
    new =[]

    for ele in list:
        i = ele - ele*(10/100)
        new.append(i)

    return new




lst = [23,43,56,76,78]

print(dist(lst))