r = int(input())
c = int(input())

count =1
for i in range(1,r+1):

    j=1
    while(j<=c):

        if j==c:
            print(count)

        else:
            print(count, end=" ")

        count+=1

        j+=1


