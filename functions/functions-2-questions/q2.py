# create a function which reverses the list


def rev(list):

    l2 = sorted(list, reverse=True)
    return l2



list = [43,23,12,76,87]

print(rev(list))