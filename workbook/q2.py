#Read a full name (one line, e.g. riya sharma). 
# Print the name in capitals, then the number of characters without spaces, then the initials in capitals (like RS).

name = input()
ls = name.split(" ")
#print(ls)
print(name.upper())
i =0
count =0
while(i<len(ls)):

    count = count + len(ls[i])


    i+=1
terms =""
for i in range(len(ls)):
    terms = terms + ls[i][0]


print(count)
print(terms.upper())
