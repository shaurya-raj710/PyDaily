# we are gonna see diagonal traversal here

r,c = map(int, input().split())
mat = []
for i in range(r):

    x = list(map(int, input().split()))


    mat.append(x)

print(mat)


# now we are gonna see the diagonal print
# d= r+c -1
# also, if diagonal is even we go up right , but r decreases
# when the diagonal is odd we go down , and the r increases



newmat=[]
for d in range(r+c-1):

    if d%2==0:

        for i in range(r-1,-1,-1):
            j=d-i

            if 0<=j<c:
                newmat.append(mat[i][j])

    else:

        for i in range(r):
            j=d-i
            if 0<=j<c:
                newmat.append(mat[i][j])

print(*newmat)

