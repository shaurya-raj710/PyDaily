# here we are gonna do the diagonal traversal

r,c = map(int, input().split())
mat =[]
for i in range(r):

    x = list(map(int, input().split()))

    mat.append(x)

print(mat)

# now doing the diagonal traversal

# we have in a 4x4 we have max (3,3)
# also, the number of diagonals is just r+c-1
newmat=[]
for d in range(r+c-1):

    for i in range(r):

        j = d-i #-------------> we know that d=i+j

        if 0<=j<c:
            newmat.append(mat[i][j])

print(*newmat)
