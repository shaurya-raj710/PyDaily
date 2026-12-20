n = int(input())

marks = list(map(int, input().split()))


more =[]
less =0
total =0
for i in marks:
    if i>=75:
        more.append(i)

    if i<40:
        less+=1

    total = total +i


if len(more)>0:
    print(*more)

else:
    print("None")


print(less)
print(total)
print(f"{total/n :.2f}")

    

