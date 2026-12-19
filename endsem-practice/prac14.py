n = int(input())

prices = input().split()
less =0
sum =0
for i in prices:
    sum = sum+int(i)

    if int(i)>=100:
        print(i, end=" ")

    if int(i)<=50:
        less = less +1

print()

print(less)
print(sum)

if sum>=1000:
    print(f"{sum*0.10:.2f}")

    
