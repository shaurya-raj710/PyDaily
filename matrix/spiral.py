# here we are gonna do a very difficult part which is spiral print

# creating the matrix

row, col = map(int, input().split())

mat =[]
for i in range(row):

    x = list(map(int, input().split()))

    mat.append(x)

print(mat)

# lets the spiral print  ------------->

top = 0
bottom = row-1
left =0
right = col-1

result =[]

while top<=bottom and left<=right:

    j=left
    while j<=right:
        result.append(mat[top][j])

        j+=1
        top+=1

    #going bottom

    i=top
    while i<=bottom:
        result.append(mat[i][right])

    #going left

    if top<=bottom:

        j=right