#count in range.......


def count_between(a,lo,hi):
    
    c =0
    s=0
    for i in a:
        if i>=lo and i<=hi:
            c+=1
            s+=i

    return c , s

n = int(input())
a = list(map(int, input().split()))
lo = int(input())
hi = int(input())
c, s = count_between(a, lo, hi)
print(c)
print(s)