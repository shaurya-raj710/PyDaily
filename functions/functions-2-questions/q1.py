# create a function which takes the input and appends the number in that list

def adder(list,num):

    # list2 = list
    list.append(num)

    return list



list = [34,43,54,32]
print(adder(list, 99))