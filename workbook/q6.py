# Problem 6. Binary Converter  ● Medium Read n (n >= 0). Print n in binary, without using bin().
#  Input: One integer n. Output: The binary digits (for 0 print 0).

n = int(input())

form =""

while(n>0):

    form = form + str(n%2)
    n = n//2

print(form[::-1])
