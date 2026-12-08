#Read a number of seconds s. Print it as hours, minutes and seconds on one line, like 2 h 5 m 9 s. 

s = int(input())
m = s//60
h=m//60
#print(h)
realm = (m)-(h*60)
#print(realh)

reals = s-m*60
print(f"{h} h {realm} m {reals} s")


