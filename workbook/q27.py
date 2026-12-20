# running total... add after each other

n = int(input())
nums = list(map(int, input().split()))

new =[]
start = 0

for i in range(len(nums)):

    x=start+nums[i]
    new.append(x)

    start = x

print(*new)