n = int(input())

price = input().split()
#print(price)

less = 0
sum = 0
for i in price:

    if int(i)>=100:
        print(i, end=" ")


    if int(i)<=50:
        less = less+1

    sum=sum+int(i)

print()

print(less)
print(sum)

if sum>=1000:
    print(f"{sum*0.10 :.2f}")

    

