# create a function which returns the max and min of the list



def max_min(lst):

    lst2 = sorted(lst)
    max = lst2[0]
    min = lst[len(lst2)-1]

    return max,min




lst = [23,43,42,56,1,90,55]

print(*(max_min(lst)))