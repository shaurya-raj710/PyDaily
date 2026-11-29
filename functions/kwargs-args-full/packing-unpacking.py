# here we are going to learn about unpacking

list = [34,54,67,78]
print(list)
# we want without brackets

print(*list)

# doing the same with dictionary

dict = {
    "name":"shaurya",
    "class":"bengio"
}
for key, vals in dict.items():
    print(key,vals)

# note : This is useful for function calls ----------> print(**dict)

