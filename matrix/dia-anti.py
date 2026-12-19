# r,c= map(int, input().split())

n = int(input())  #size of the matrix
mat =[]
for i in range(n):
    

        x = list(map(int, input().split()))

        mat.append(x)

print(mat)

# now diagonal sum

r=0
dsum =0
while(r<n):
        ele = mat[r][r]
        dsum = dsum + ele

        r+=1

print("diagonal: ", dsum)


# now anti diagonal

r =0
asum =0
while(r<n):

        # we know i+j = N-1 ---------------> j = N-1-i

        ele = mat[r][n-1-r]
        asum = asum + ele 

        r+=1
print(asum)



