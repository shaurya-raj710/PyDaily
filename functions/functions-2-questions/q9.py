# create a function which returns the sum and average of teh list

def sum_avg(list):

    sum =0
    for ele in list:
        sum = sum +ele

    avg = sum//len(list)

    print("sum: ", sum, "Avg: ", avg)


lst = [34,43,56,76,23,32]

sum_avg(lst)