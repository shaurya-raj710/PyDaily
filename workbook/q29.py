# remove the duplicates...

n = int(input())

nums = list(map(int, input().split()))

new = set(nums)
print(*new)