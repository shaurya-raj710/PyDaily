#Read n (n >= 1). Print Yes if n is a power of two (1, 2, 4, 8, ...), otherwise No.
#  Hint: a power of two has exactly one 1 bit, so n & (n - 1) is 0.

n = int(input())

if n & (n-1) ==0:
    print("Yes")

# it is a good question to improve your concept