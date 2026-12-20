# move zeros to the end

n = int(input())

nums = list(map(int,input().split()))

for i in range(len(nums)):

    x= nums[i]
    if x==0:
        nums.remove(x)

        nums.append(x)

print(*nums)