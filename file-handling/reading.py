with open("notes.txt") as f:
    whole = f.read() # (a) one big ____________
print(whole)
# with open("notes.txt") as f:
#     lines = f.readlines() # (b) a ____________ of lines (each ends with \n)

# print(lines)
# with open("notes.txt") as f:
#     for line in f: # (c) iterate the file DIRECTLY
#         print(line.rstrip()) # rstrip() drops the trailing newline

