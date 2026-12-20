n = int(input())

prices = list(map(int, input().split()))

total = 0
less =0
great = []

for i in prices:

    if i<=50:
        less+=1

    if i>100:
        great.append(i)

    total = total + i

print(*great)
print(less)
print(total)

if total>1000:
    print(f"{total-(total*0.1) :.2f}")

else:
    print(f"{total:.2f}")