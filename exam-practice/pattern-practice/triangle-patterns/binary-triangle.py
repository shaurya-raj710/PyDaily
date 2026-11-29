# binary triangle

n = int(input())

for i in range(1,n+1):

    val = 1

    if i%2==0:
        val = 0

    else:
        val =1

    for j in range(1, i+1):


        if j==i:
            print(val)
            if val ==1:
                        val =0
            elif val ==0:
                        val =1
        else:
            print(val, end="")
        if val ==1:
            val =0
        elif val ==0:
            val =1

    

