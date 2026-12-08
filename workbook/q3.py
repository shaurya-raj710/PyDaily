#Read a line of text. Count the vowels (a, e, i, o, u) and the consonants (all other letters). 
# Ignore case; spaces, digits and symbols are not counted.


s = input()

vow =0
con =0
space =0

for i in s:
    #print(i)
    i.lower()
    if (i=="a" or i=="e" or i=="i" or i=="o" or i=="u"):
        vow = vow+1
    elif i==" ":
        space+=1

    else:
        con+=1

print(vow)
print(con)