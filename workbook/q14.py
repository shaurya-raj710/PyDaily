#Read n. Using a while loop, print the sum of all multiples of 3 from 1 to n.

n = int(input())

for i in range(1,n+1):

    if i ==n:
        print(3*i)
    else:
        print(3*i, end=" ")