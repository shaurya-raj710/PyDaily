#A perfect number equals the sum of its divisors smaller than itself (6 = 1 + 2 + 3).
#  Read n and print Perfect or Not Perfect.


n = int(input())

sum =0

for i in range(1,(n//2)+1):

    if n%i==0:
        sum = sum +i

if sum == n:
    print("Perfect")

else:
    print("Not Perfect")