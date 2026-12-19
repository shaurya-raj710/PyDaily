# we are gonna create a 3d matrix...

A,B,C = map(int, input().split())

cube =[]
a=0
while(a<A):

    page =[]
    b=0
    while(b<B):
        row = list(map(int, input().split()))

        page.append(row)

        b+=1

    cube.append(page)
    a+=1


print(cube)