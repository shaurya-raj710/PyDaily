# here we are going to create a transpose of the matrix

r,c = map(int, input().split())
mat=[]
for i in range(r):

    x = list(map(int, input().split()))

    mat.append(x)

print(mat)

# in transpose, i becomes j and vice versa

j =0
while(j<c):

    i =0
    while(i<r):

        print(mat[i][j], end=" ")

        i+=1

    print()
    j+=1

        
