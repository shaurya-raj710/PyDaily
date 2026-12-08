#Read the coordinates x and y of a point. Print Quadrant 1, Quadrant 2, Quadrant 3 or Quadrant 4.
#  If the point is on an axis print X-axis or Y-axis, and for (0, 0) print Origin.

a,b = map(int, input().split())

if a ==0:
    print("Y-axis")

elif b==0:
    print("X-axis")

elif a>0 and b>0:
    print("Quadrant 1")

elif a<0 and b>0:
    print("Quadrant 2")

elif a<0 and b<0:
    print("Quadrant 3")

elif a>0 and b<0:
    print("Quadrant 4")