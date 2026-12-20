# rotate right

n = int(input())
nums = list(map(int, input().split()))
k = int(input())  # how many times krna hai, rotate

if n>0:
    k=k%n   #rotatting n times gives the same back, so we are using this


    step =0
    while step<k:

        last = nums.pop()
        nums.append(0,last)

        step+=1

print(*nums)